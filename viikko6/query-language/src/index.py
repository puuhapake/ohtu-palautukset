from statistics import Statistics
from player_reader import PlayerReader
from matchers import QueryBuilder
from query_parser import parse_query

def main():
    url = "https://studies.cs.helsinki.fi/nhlstats/2024-25/players.txt"
    reader = PlayerReader(url)
    stats = Statistics(reader)

    query = QueryBuilder()
    matcher = (query
        .one_of(
            query.plays_in("PHI")
                .has_at_least(10, "assists")
                .has_fewer_than(10, "goals"),
            query.plays_in("EDM")
                .has_at_least(50, "points")
        ).build())

    matcher = parse_query("team = NYR and goals >= 10 and goals < 20")

    for player in stats.matches(matcher):
        print(player)


if __name__ == "__main__":
    main()
