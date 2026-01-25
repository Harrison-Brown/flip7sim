from abc import ABC, abstractmethod
from flip7sim.player import Action

class Strategy(ABC):
    @abstractmethod
    def hit_or_stand(self, player, gamestate) -> Action:
        pass

class RandomStrategy(Strategy):
    def hit_or_stand(self, player, gamestate) -> Action:
        import random
        return random.choice([Action.HIT, Action.STAND])
    
class HitBelowNPointsStrategy(Strategy):
    def __init__(self, n: int):
        self.n = n

    def hit_or_stand(self, player, gamestate) -> Action:
        if sum(player.hand) < self.n:
            return Action.HIT
        else:
            return Action.STAND
        
class HitBelowNCardsStrategy(Strategy):
    def __init__(self, n: int):
        self.n = n

    def hit_or_stand(self, player, gamestate) -> Action:
        if len(player.hand) < self.n:
            return Action.HIT
        else:
            return Action.STAND
        
class HitUntilAllOthersStandStrategy(Strategy):
    def hit_or_stand(self, player, gamestate) -> Action:
        if all(pstate.stand for pstate in gamestate.playerstates if pstate != player.state):
            return Action.STAND
        else:
            return Action.HIT
        
class HitUntilHighCardStrategy(Strategy):
    def __init__(self, high_card: int):
        self.high_card = high_card

    def hit_or_stand(self, player, gamestate) -> Action:
        if any(card >= self.high_card for card in player.hand):
            return Action.STAND
        else:
            return Action.HIT
        
class HitUntilNHighCardsStrategy(Strategy):
    def __init__(self, n: int, high_card: int):
        self.n = n
        self.high_card = high_card

    def hit_or_stand(self, player, gamestate) -> Action:
        high_card_count = sum(1 for card in player.hand if card >= self.high_card)
        if high_card_count >= self.n:
            return Action.STAND
        else:
            return Action.HIT