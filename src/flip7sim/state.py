from dataclasses import dataclass, field
from flip7sim.util import Action
from abc import ABC, abstractmethod


@dataclass(frozen=True)
class PlayerState:
    hand: list[int]
    score: int
    last_action: Action | None

@dataclass(frozen=True)
class GameState:
    playerstates: list[PlayerState]
    remaining_deck: list[int]

@dataclass(frozen=True)
class StrategyState:
    pass