from dataclasses import dataclass
from enum import Enum, auto

class PlayerAction(Enum):
    HIT = auto()
    STAND = auto()

    def __str__(self) -> str:
        return self.name.capitalize()
    
class PlayerStatus(Enum):
    ACTIVE = auto()
    STANDING = auto()
    BUSTED = auto()

    def __str__(self) -> str:
        return self.name.capitalize()
    
@dataclass(frozen=True)
class PlayerState:
    hand: list[int]
    score: int
    last_action: PlayerAction | None

@dataclass(frozen=True)
class GameState:
    playerstates: list[PlayerState]
    remaining_deck: list[int]
    round: int

@dataclass(frozen=True)
class PlayerRoundResult:
    player_id: int
    player_name: str
    strategy_name: str
    score: int
    hand: list[int]
    status: PlayerStatus

@dataclass(frozen=True)
class RoundResult:
    round_number: int
    player_results: list[PlayerRoundResult]

    def print_table(self) -> str:
        from tabulate import tabulate
        return tabulate(
            [[
                pr.player_id,
                pr.player_name,
                pr.score,
                pr.hand,
                pr.status
            ] for pr in self.player_results],
            headers=["Player ID", "Player Name", "Strategy", "Score", "Hand", "Status"]
        )

@dataclass(frozen=True)
class GameResult:
    round_results: list[RoundResult]

    @property
    def final_scores(self) -> list[tuple[int, str, int]]:
        return sorted([(pr.player_id, pr.player_name, pr.score) for pr in self.round_results[-1].player_results])
    
    @property
    def winner(self) -> tuple[str, int]:
        final_scores = self.final_scores
        winner = max(final_scores, key=lambda x: x[2])
        return (winner[1], winner[2])
    
    @property
    def total_rounds(self) -> int:
        return len(self.round_results)

    @property
    def player_statistics(self) -> dict[str, dict[str, float]]:
        # This whole thing is wrong!!
        stats: dict[str, dict[str, float]] = {}
        for round_result in self.round_results:
            for pr in round_result.player_results:
                if pr.player_name not in stats:
                    stats[pr.player_name] = {'rounds_played': 0, 'total_score': 0, 'busts': 0}
                stats[pr.player_name]['rounds_played'] += 1
                stats[pr.player_name]['total_score'] += pr.score # This is wrong!!
                if pr.status == PlayerStatus.BUSTED:
                    stats[pr.player_name]['busts'] += 1
        for player_name, data in stats.items():
            data['average_score'] = data['total_score'] / data['rounds_played'] if data['rounds_played'] > 0 else 0.0
        return stats
    
    @property
    def print_player_statistics(self) -> str:
        from tabulate import tabulate
        table = []
        for player_name, data in self.player_statistics.items():
            table.append([
                player_name,
                data['rounds_played'],
                data['total_score'],
                f"{data['average_score']:.2f}",
                data['busts']
            ])
        return tabulate(table, headers=["Player Name", "Rounds Played", "Total Score", "Average Score", "Busts"])
    
@dataclass(frozen=True)
class PlayerStatistics:
    rounds_played: int
    final_score: int
    busts: int

    @property
    def average_round_points(self) -> float:
        return self.final_score / self.rounds_played
    
    