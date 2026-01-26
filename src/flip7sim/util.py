from dataclasses import dataclass
from enum import Enum, auto

class PlayerAction(Enum):
    HIT = auto()
    STAND = auto()

class PlayerStatus(Enum):
    ACTIVE = auto()
    STANDING = auto()
    BUSTED = auto()

@dataclass(frozen=True)
class PlayerState:
    hand: list[int]
    score: int
    last_action: PlayerAction | None

@dataclass(frozen=True)
class GameState:
    playerstates: list[PlayerState]
    remaining_deck: list[int]