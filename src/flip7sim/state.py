from dataclasses import dataclass, field
from flip7sim.util import PlayerAction


@dataclass(frozen=True)
class PlayerState:
    hand: list[int]
    score: int
    last_action: PlayerAction | None

@dataclass(frozen=True)
class GameState:
    playerstates: list[PlayerState]
    remaining_deck: list[int]

@dataclass(frozen=True)
class StrategyState:
    pass