class Player:
    def __init__(self, name):
        self.name = name
        self.score = 0

class TennisGame:
    def __init__(self, player1, player2):
        if player1 == player2:
            raise ValueError("Player names should be unique.")

        self.players = [
            Player(player1),
            Player(player2)
        ]

    def _get_player(self, name):
        for player in self.players:
            if player.name == name:
                return player
        raise ValueError(f"Unknown player name {name}.")

    def won_point(self, name):
        player = self._get_player(name)
        player.score += 1

    def _get_advantage(self, difference):
        if difference == 1:
            return "Advantage player1"
        if difference >= 2:
            return "Win for player1"
        if difference == -1:
            return "Advantage player2"
        if difference <= -2:
            return "Win for player2"

    def _get_string(self, score):
        match score:
            case 0: return "Love"
            case 1: return "Fifteen"
            case 2: return "Thirty"
            case 3: return "Forty"

    def get_score(self):
        player1, player2 = self.players

        if player1.score == player2.score:
            match player1.score:
                case 0: return "Love-All"
                case 1: return "Fifteen-All"
                case 2: return "Thirty-All"
                case _: return "Deuce"

        if max(player1.score, player2.score) >= 4:
            return self._get_advantage(player1.score - player2.score)

        result = self._get_string(player1.score)
        result += "-"
        result += self._get_string(player2.score)
        
        return result
