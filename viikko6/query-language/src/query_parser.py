import re

from matchers import QueryBuilder


_TERM_PATTERN = re.compile(
    r"(?:(not)\s+)?"
    r"(?:team\s*=\s*([A-Za-z0-9_-]+)|"
    r"([A-Za-z_][A-Za-z0-9_]*)\s*(>=|<)\s*(-?\d+))",
    re.IGNORECASE,
)


def _split(expression, operator):
    return re.split(rf"\s+{operator}\s+", expression, flags=re.IGNORECASE)


def _parse_term(term):
    match = _TERM_PATTERN.fullmatch(term.strip())
    if match is None:
        raise ValueError(f"Invalid query term: {term!r}")

    negated, team, attribute, operator, value = match.groups()

    if team is not None:
        method = "plays_in"
        arguments = (team,)
    elif operator == ">=":
        method = "has_at_least"
        arguments = (int(value), attribute)
    else:
        method = "has_fewer_than"
        arguments = (int(value), attribute)

    return method, arguments, negated is not None


def _build_clause(clause):
    terms = _split(clause, "and")
    if not all(term.strip() for term in terms):
        raise ValueError("AND requires a query term on both sides")

    builder = None
    for term in terms:
        method, arguments, negated = _parse_term(term)
        term_builder = getattr(QueryBuilder(), method)(*arguments)
        if negated:
            term_builder = term_builder.negate()
        builder = (term_builder if builder is None
                   else builder.and_query(term_builder))

    return builder


def parse_query(expression):
    """Parse a query string into a matcher built with ``QueryBuilder``.

    Supported terms are ``team = TEAM``, ``ATTRIBUTE >= NUMBER`` and
    ``ATTRIBUTE < NUMBER``. ``not`` negates one term, ``and`` binds more
    tightly than ``or``, and parentheses are not supported.
    """
    if not isinstance(expression, str) or not expression.strip():
        raise ValueError("Query must be a non-empty string")

    clauses = _split(expression.strip(), "or")
    if not all(clause.strip() for clause in clauses):
        raise ValueError("OR requires a query clause on both sides")

    builders = [_build_clause(clause) for clause in clauses]
    if len(builders) == 1:
        return builders[0].build()

    return QueryBuilder().one_of(*builders).build()
