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