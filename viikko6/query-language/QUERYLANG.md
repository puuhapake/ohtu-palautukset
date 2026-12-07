# String query language

This exercise supports a small string-based query language for filtering NHL
players. The parser turns a query into a matcher from the existing
`QueryBuilder` API, so the string syntax reuses the same player predicates and
matching behavior as queries built directly in Python.

## Syntax

The grammar is intentionally small and does not include parentheses:

```text
query   := clause ("or" clause)*
clause  := term ("and" term)*
term    := ["not"] atom
atom    := "team" "=" TEAM
         | ATTRIBUTE ">=" INTEGER
         | ATTRIBUTE "<" INTEGER
```

The keywords `and`, `or`, `not`, and `team` are case-insensitive. Team values
are matched exactly against the player's team. Attribute names must match the
`Player` object's property names, including case (for example, `goals`,
`assists`, and `points`). Spaces around operators are optional.

### Operators and precedence

* `team = TEAM` matches players whose team equals `TEAM`.
* `attribute >= number` matches when the attribute is greater than or equal to
  the integer threshold.
* `attribute < number` matches when the attribute is less than the integer
  threshold.
* `not` negates the single atom immediately following it.
* `and` requires both terms to match. It binds more tightly than `or`.
* `or` matches if at least one clause matches.

For example:

```text
team = NYR and goals >= 10 and goals < 20
```

matches NYR players whose goal count is from 10 through 19. A mixed expression
is grouped as follows:

```text
team = NYR or team = EDM and goals >= 10
```

```text
team = NYR or (team = EDM and goals >= 10)
```

Parentheses in this illustration explain the grouping; parentheses are not
accepted in query strings. Negation applies to one term, so:

```text
team = NYR and not goals >= 10
```

means an NYR player whose goals are *not* at least 10 (in other words, fewer
than 10 goals).

```mermaid
flowchart TD
    Q[Query] --> O[OR-separated clauses]
    O --> C1[Clause: AND-separated terms]
    O --> C2[Another clause]
    C1 --> T1[Term]
    C1 --> T2[Term]
    T1 --> N{Starts with not?}
    N -->|yes| X[Negate this atom]
    N -->|no| A[Build atom]
    X --> A
```

## Usage

Import `parse_query` from `query_parser`, then pass the returned matcher to
`Statistics.matches`:

```python
from player_reader import PlayerReader
from query_parser import parse_query
from statistics import Statistics

reader = PlayerReader("https://example.test/players.txt")
stats = Statistics(reader)

matcher = parse_query("team = NYR and goals >= 10 and goals < 20")
players = stats.matches(matcher)

for player in players:
    print(player)
```

`parse_query` returns a matcher with a `test(player)` method. It can be used
with `Statistics.matches` or applied directly to a `Player`. Empty queries,
unsupported operators, malformed terms, and invalid thresholds raise
`ValueError`. A syntactically valid attribute name that is absent from a
particular player object will raise `AttributeError` when that matcher is
tested.

## Implementation

The parser lives in `src/query_parser.py`. It separates a query into `or`
clauses first, then into `and` terms, which implements the precedence without
building a separate evaluator. Each atom is translated to the corresponding
existing builder call:

| String atom | `QueryBuilder` operation |
| --- | --- |
| `team = NYR` | `plays_in("NYR")` |
| `goals >= 10` | `has_at_least(10, "goals")` |
| `goals < 20` | `has_fewer_than(20, "goals")` |
| `not <atom>` | Build the atom and call `negate()` |

Terms in a clause are joined by `QueryBuilder.and_query`; multiple clauses are
combined by the existing `QueryBuilder.one_of`. The builder methods create
the existing `And`, `Or`, `PlaysIn`, `HasAtLeast`, `HasFewerThan`, and `Not`
matchers. There is no separate string-query implementation of player
matching.

```mermaid
flowchart LR
    S[Query string] --> P[parse_query]
    P -->|split OR, then AND| B[QueryBuilder composition]
    B -->|plays_in / has_at_least / has_fewer_than| M[Existing matchers]
    B -->|and_query / one_of / negate| M
    M --> T[matcher.test(player)]
    T --> R[Statistics.matches]
```

Unit tests are in `src/tests/test_query_parser.py`. Run them from the exercise
directory with:

```sh
python -m unittest discover -s src/tests -v
```
