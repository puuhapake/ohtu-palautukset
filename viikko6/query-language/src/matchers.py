class And:
    def __init__(self, *matchers):
        self._matchers = matchers

    def test(self, player):
        for matcher in self._matchers:
            if not matcher.test(player):
                return False

        return True


class Or:
    def __init__(self, *matchers):
        self._matchers = matchers
    
    def test(self, player):
        for matcher in self._matchers:
            if matcher.test(player):
                return True
        
        return False


class PlaysIn:
    def __init__(self, team):
        self._team = team

    def test(self, player):
        return player.team == self._team


class HasAtLeast:
    def __init__(self, value, attr):
        self._value = value
        self._attr = attr

    def test(self, player):
        player_value = getattr(player, self._attr)

        return player_value >= self._value


class HasFewerThan:
    def __init__(self, value, attr):
        self._value = value
        self._attr = attr
    
    def test(self, player):
        player_value = getattr(player, self._attr)
        
        return player_value < self._value


class All:
    def __init__(self):
        pass

    def test(self, player):
        return True


class Not:
    def __init__(self, cond):
        self._cond = cond
    
    def test(self, player):
        return not self._cond.test(player)


class QueryBuilder:
    def __init__(self, builder=All):
        self._build_query = builder
    
    def one_of(self, *queries):
        def one_of_queries():
            return And(self._build_query(), Or(*[q.build() for q in queries]))
        return QueryBuilder(one_of_queries)

    def and_query(self, query):
        def and_query_builder():
            return And(self._build_query(), query.build())
        return QueryBuilder(and_query_builder)

    def plays_in(self, team):
        def plays_in_query():
            return And(self._build_query(), PlaysIn(team))
        return QueryBuilder(plays_in_query)

    def has_at_least(self, value, attr):
        def has_at_least_query():
            return And(self._build_query(), HasAtLeast(value, attr))
        return QueryBuilder(has_at_least_query)

    def has_fewer_than(self, value, attr):
        def has_fewer_than_query():
            return And(self._build_query(), HasFewerThan(value, attr))
        return QueryBuilder(has_fewer_than_query)

    def negate(self):
        def negated_query():
            return Not(self._build_query())
        return QueryBuilder(negated_query)

    def build(self):
        return self._build_query()
