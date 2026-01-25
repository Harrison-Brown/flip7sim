from enum import Enum, auto
from flip7sim.strategy import Strategy, RandomStrategy
from flip7sim.state import PlayerState, GameState
from flip7sim.util import Action
from dataclasses import dataclass, field

@dataclass
class Player:
    strategy: Strategy
    hand: list[int] = field(default_factory=list[int])
    score: int = 0
    last_action: Action | None = None

    @property
    def state(self) -> PlayerState:
        return PlayerState(self.hand, self.score, self.last_action)

    def hit_or_stand(self, gamestate: GameState) -> Action:
        action = self.strategy.hit_or_stand(self.state, gamestate)
        self.last_action = action
        if action == Action.STAND:
            self.score += sum(self.hand)

        return action
    


if __name__ == "__main__":
    player = Player(RandomStrategy())
    print(player.hand, player.score)