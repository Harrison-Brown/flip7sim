from dataclasses import dataclass
from flip7sim.player import Player
from flip7sim.state import GameState, PlayerState
from flip7sim.util import PlayerAction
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
    def __init__(self, *players: Player):
        self.players: list[Player] = list(players)
        self.deck = Deck()

    @property
    def state(self) -> 'GameState':
        playerstates = [player.state for player in self.players]
        return GameState(playerstates, self.deck.cards.copy())
    
    @property
    def scoreboard(self) -> list[tuple[str, int]]:
        return [(player.name, player.score) for player in self.players]

    def run_sim(self) -> None:
        while max(player.score for player in self.players) < 200:

            # Initial deal
            for player in self.players:
                player.hand.append(self.deck.draw_card())

            # Player turns
            while len(active_players := [p for p in self.players if p.last_action != PlayerAction.STAND]) > 0:
                for player in active_players:
                    action = player.hit_or_stand(self.state)
                    if action == PlayerAction.HIT:
                        player.hand.append(self.deck.draw_card())

            # Discard hands
            for player in self.players:
                self.deck.discard_pile.extend(player.hand)
        

