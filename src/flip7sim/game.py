from dataclasses import dataclass
from flip7sim.player import Player, PlayerState
import random


class Deck:
    def __init__(self):
        self.cards: list[int] = [0] + [i for i in range(1, 13) for _ in range(i)]
        random.shuffle(self.cards)
        self.discard_pile: list[int] = []

    def shuffle(self):
        self.cards += self.discard_pile
        random.shuffle(self.cards)
        self.discard_pile.clear()

    def draw_card(self) -> int:
        if not self.cards:
            self.shuffle()
        return self.cards.pop()
    

class Game:
    def __init__(self, players: list[Player]):
        self.players = players
        self.deck = Deck()

    @property
    def state(self) -> 'GameState':
        playerstates = [player.state for player in self.players]
        return GameState(playerstates, self.deck.cards.copy())
    
    def run_sim(self) -> None:
        pass

@dataclass
class GameState:
    playerstates: list[PlayerState]
    remaining_deck: list[int]

