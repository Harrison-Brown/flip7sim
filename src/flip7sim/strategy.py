from abc import ABC, abstractmethod
from flip7sim.util import GameState, PlayerAction, PlayerState
from dataclasses import dataclass
import random
from flip7sim.logger import get_logger
from typing import Callable, Type

PlayerActionFunction = Callable[[PlayerState, GameState], PlayerAction]

logger = get_logger(__name__)

class Strategy(ABC):

    @abstractmethod
    def hit_or_stand(self, player: PlayerState, gamestate: GameState) -> PlayerAction:
        pass

    @property
    def name(self) -> str:
        return self.__class__.__name__

    def __str__(self) -> str:
        return f'{self.__class__.__name__}({", ".join(f"{k}={v}" for k, v in self.__dict__.items())})'
    
    def always_hit_on_6_wrapper(self, f: PlayerActionFunction) -> PlayerActionFunction:
        def wrapper(player: PlayerState, gamestate: GameState) -> PlayerAction:
            if len(player.hand) == 6:
                return PlayerAction.HIT
            return f(player, gamestate)
        return wrapper

class RandomStrategy(Strategy):
    def hit_or_stand(self, player: PlayerState, gamestate: GameState) -> PlayerAction:

        return random.choice([PlayerAction.HIT, PlayerAction.STAND])
    
class HitBelowNPointsStrategy(Strategy):
    def __init__(self, n: int):
        self.n = n
    
    @property
    def name(self) -> str:
        return f'HitBelow{self.n}PointsStrategy'

    def hit_or_stand(self, player: PlayerState, gamestate: GameState) -> PlayerAction:
        if sum(player.hand) < self.n:
            return PlayerAction.HIT
        else:
            return PlayerAction.STAND

class HitBelowNCardsStrategy(Strategy):
    def __init__(self, n: int):
        self.n = n

    @property
    def name(self) -> str:
        return f'HitBelow{self.n}CardsStrategy'
  
    def hit_or_stand(self, player: PlayerState, gamestate: GameState) -> PlayerAction:
        if len(player.hand) < self.n:
            return PlayerAction.HIT
        else:
            return PlayerAction.STAND
        
class HitUntilAllOthersStandStrategy(Strategy):
    def hit_or_stand(self, player: PlayerState, gamestate: GameState) -> PlayerAction:
        for pstate in gamestate.playerstates:
            if pstate != player and pstate.last_action != PlayerAction.STAND:
                return PlayerAction.HIT
        return PlayerAction.STAND
        
class HitUntilHighCardStrategy(Strategy):
    def __init__(self, high_card: int):
        self.high_card = high_card

    @property
    def name(self) -> str:
        return f'HitUntil{self.high_card}Strategy'

    def hit_or_stand(self, player: PlayerState, gamestate: GameState) -> PlayerAction:
        if any(card >= self.high_card for card in player.hand):
            return PlayerAction.STAND
        else:
            return PlayerAction.HIT
        
class HitUntilNAboveHighCardsStrategy(Strategy):
    def __init__(self, n: int, high_card: int):
        self.n = n
        self.high_card = high_card

    @property
    def name(self) -> str:
        return f'HitUntil{self.n}Above{self.high_card}Strategy'

    def hit_or_stand(self, player: PlayerState, gamestate: GameState) -> PlayerAction:
        high_card_count = sum(1 for card in player.hand if card >= self.high_card)
        if high_card_count >= self.n:
            return PlayerAction.STAND
        else:
            return PlayerAction.HIT
        
class HitIfPToBustStrategy(Strategy):
    def __init__(self, p: float):
        self.p = p

    @property
    def name(self) -> str:
        return f'HitIf{int(self.p * 100)}%ToBustStrategy'

    def hit_or_stand(self, player: PlayerState, gamestate: GameState) -> PlayerAction:
        bust_cards = [card for card in gamestate.remaining_deck if card in player.hand]
        p_bust = len(bust_cards) / len(gamestate.remaining_deck) if gamestate.remaining_deck else 0.0
        if p_bust < self.p:
            return PlayerAction.HIT
        else:
            return PlayerAction.STAND
        

# Gamble at beginning, then play safe
class GambleNTurnsThenSafeStrategy(Strategy):
    def __init__(self, gamble_turns: int = 2):
        self.gamble_turns = gamble_turns

    @property
    def name(self) -> str:
        return f'Gamble{self.gamble_turns}TurnsThenSafeStrategy'
    
    def hit_or_stand(self, player: PlayerState, gamestate: GameState) -> PlayerAction:
        if gamestate.round <= self.gamble_turns:
            # Need gamble definition
            pass
        else:
            # Play safe definition
            pass

        raise NotImplementedError("GambleNTurnsThenSafeStrategy is not yet implemented.")        
    
if __name__ == "__main__":
    strategy = HitBelowNPointsStrategy(15)
    print(strategy)
    print(strategy.name)
