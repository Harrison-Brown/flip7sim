from enum import Enum, auto

class PlayerAction(Enum):
    HIT = auto()
    STAND = auto()

class PlayerStatus(Enum):
    ACTIVE = auto()
    STANDING = auto()
    BUSTED = auto()