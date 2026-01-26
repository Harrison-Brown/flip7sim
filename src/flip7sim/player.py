from enum import Enum, auto
from flip7sim.strategy import Strategy, RandomStrategy
from flip7sim.state import PlayerState, GameState
from flip7sim.util import PlayerAction, PlayerStatus
from dataclasses import dataclass, field

@dataclass
class Player:
    strategy: Strategy
    hand: list[int] = field(default_factory=list[int])
    score: int = 0
    last_action: PlayerAction | None = None
    status: PlayerStatus = PlayerStatus.ACTIVE

    @property
    def name(self) -> str:
        return str(self.strategy).replace('Strategy', 'Player')

    @property
    def state(self) -> PlayerState:
        return PlayerState(self.hand, self.score, self.last_action)

    def hit_or_stand(self, gamestate: GameState) -> PlayerAction:
        action = self.strategy.hit_or_stand(self.state, gamestate)
        self.last_action = action
        if action == PlayerAction.STAND:
            self.score += sum(self.hand)
        return action
    
    

    def __repr__(self) -> str:
        return f'Player({", ".join(f"{k}={v}" for k, v in self.__dict__.items())})'
    
    def __str__(self) -> str:
        return self.__repr__()


if __name__ == "__main__":
    player = Player(RandomStrategy())
    # print(player.hand, player.score)
    print(player)
    print(player.name)