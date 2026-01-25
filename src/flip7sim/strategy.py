from abc import ABC, abstractmethod
from flip7sim.util import Action
from flip7sim.state import PlayerState, GameState, StrategyState
from dataclasses import dataclass


class Strategy(ABC):
    @abstractmethod
    def hit_or_stand(self, player: PlayerState, gamestate: GameState) -> Action:
        pass

    def __str__(self) -> str:
        return f'{self.__class__.__name__}({", ".join(f"{k}={v}" for k, v in self.__dict__.items())})'

class RandomStrategy(Strategy):
    def hit_or_stand(self, player: PlayerState, gamestate: GameState) -> Action:
        import random
        return random.choice([Action.HIT, Action.STAND])
    
class HitBelowNPointsStrategy(Strategy):
    def __init__(self, n: int):
        self.n = n

    def hit_or_stand(self, player: PlayerState, gamestate: GameState) -> Action:
        if sum(player.hand) < self.n:
            return Action.HIT
        else:
            return Action.STAND

@dataclass
class HitBelowNCardsStrategy(Strategy):
    def __init__(self, n: int):
        self.n = n

    def hit_or_stand(self, player: PlayerState, gamestate: GameState) -> Action:
        if len(player.hand) < self.n:
            return Action.HIT
        else:
            return Action.STAND
        
class HitUntilAllOthersStandStrategy(Strategy):
    def hit_or_stand(self, player: PlayerState, gamestate: GameState) -> Action:
        for pstate in gamestate.playerstates:
            if pstate != player and pstate.last_action != Action.STAND:
                return Action.HIT
        return Action.STAND
        
class HitUntilHighCardStrategy(Strategy):
    def __init__(self, high_card: int):
        self.high_card = high_card

    def hit_or_stand(self, player: PlayerState, gamestate: GameState) -> Action:
        if any(card >= self.high_card for card in player.hand):
            return Action.STAND
        else:
            return Action.HIT
        
class HitUntilNAboveHighCardsStrategy(Strategy):
    def __init__(self, n: int, high_card: int):
        self.n = n
        self.high_card = high_card

    def hit_or_stand(self, player: PlayerState, gamestate: GameState) -> Action:
        high_card_count = sum(1 for card in player.hand if card >= self.high_card)
        if high_card_count >= self.n:
            return Action.STAND
        else:
            return Action.HIT
        
if __name__ == "__main__":
    strategy = HitBelowNPointsStrategy(15)
    print(strategy)
