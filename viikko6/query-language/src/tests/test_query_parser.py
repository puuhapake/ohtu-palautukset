import unittest

from matchers import QueryBuilder
from player import Player
from query_parser import parse_query


class QueryParserTests(unittest.TestCase):
    def setUp(self):
        self.nyr_player = Player("NYR player", "NYR", 15, 20)
        self.edm_player = Player("EDM player", "EDM", 8, 30)

    def test_team_term(self):
        matcher = parse_query("team = NYR")

        self.assertTrue(matcher.test(self.nyr_player))
        self.assertFalse(matcher.test(self.edm_player))

    def test_numeric_terms(self):
        at_least = parse_query("goals >= 15")
        fewer_than = parse_query("assists < 25")

        self.assertTrue(at_least.test(self.nyr_player))
        self.assertFalse(at_least.test(self.edm_player))
        self.assertTrue(fewer_than.test(self.nyr_player))
        self.assertFalse(fewer_than.test(self.edm_player))

    def test_points_attribute(self):
        matcher = parse_query("points >= 37")

        self.assertFalse(matcher.test(self.nyr_player))
        self.assertTrue(matcher.test(self.edm_player))

    def test_and_combines_all_terms(self):
        matcher = parse_query(
            "team = NYR and goals >= 10 and goals < 20"
        )

        self.assertTrue(matcher.test(self.nyr_player))
        self.assertFalse(matcher.test(self.edm_player))

    def test_or_combines_clauses(self):
        matcher = parse_query("team = NYR or team = EDM")

        self.assertTrue(matcher.test(self.nyr_player))
        self.assertTrue(matcher.test(self.edm_player))

    def test_and_has_precedence_over_or(self):
        matcher = parse_query(
            "team = NYR or team = EDM and goals >= 10"
        )

        self.assertTrue(matcher.test(self.nyr_player))
        self.assertFalse(matcher.test(self.edm_player))

    def test_not_negates_one_term_in_a_clause(self):
        matcher = parse_query("not team = NYR and goals >= 10")

        self.assertFalse(matcher.test(self.nyr_player))
        self.assertFalse(matcher.test(self.edm_player))

    def test_not_after_and_negates_only_the_next_term(self):
        matcher = parse_query("team = NYR and not goals >= 10")
        low_scoring_nyr = Player("Low scorer", "NYR", 8, 5)

        self.assertFalse(matcher.test(self.nyr_player))
        self.assertFalse(matcher.test(self.edm_player))
        self.assertTrue(matcher.test(low_scoring_nyr))

    def test_not_can_negate_numeric_term(self):
        matcher = parse_query("not goals >= 10")

        self.assertFalse(matcher.test(self.nyr_player))
        self.assertTrue(matcher.test(self.edm_player))

    def test_not_uses_existing_query_builder_matcher(self):
        matcher = QueryBuilder().plays_in("NYR").negate().build()

        self.assertFalse(matcher.test(self.nyr_player))
        self.assertTrue(matcher.test(self.edm_player))

    def test_empty_or_malformed_queries_raise_value_error(self):
        invalid_queries = (
            "",
            "   ",
            "team =",
            "goals >= many",
            "team = NYR and",
            "or team = NYR",
            "goals > 10",
            "not not team = NYR",
            "(team = NYR)",
        )

        for query in invalid_queries:
            with self.subTest(query=query):
                with self.assertRaises(ValueError):
                    parse_query(query)


if __name__ == "__main__":
    unittest.main()
