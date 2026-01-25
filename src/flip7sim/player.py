from enum import Enum, auto
from flip7sim.strategy import Strategy, RandomStrategy
from dataclasses import dataclass, field
from flip7sim.game import GameState

class Action(Enum):
    HIT = auto()
    STAND = auto()

@dataclass
class Player:
    strategy: Strategy
    hand: list[int] = field(default_factory=list[int])
    score: int = 0
    stand: bool = False

    @property
    def state(self) -> PlayerState:
        return PlayerState(self.hand, self.score, self.stand)

    def hit_or_stand(self, gamestate: GameState) -> Action:
        action = self.strategy.hit_or_stand(self, gamestate)
        if action == Action.STAND:
            self.stand = True
        return action
    
@dataclass
class PlayerState:
    hand: list[int]
    score: int
    stand: bool

if __name__ == "__main__":
    player = Player(RandomStrategy())
    print(player.hand, player.score)