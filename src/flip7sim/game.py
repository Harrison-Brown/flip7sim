from dataclasses import dataclass
from flip7sim.player import Player
from flip7sim.state import GameState, PlayerState
from flip7sim.util import PlayerAction, PlayerStatus
from flip7sim.strategy import RandomStrategy
from flip7sim.logger import get_logger
import random

logger = get_logger(__name__)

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
    
    @property
    def active_players(self) -> list[Player]:
        return [player for player in self.players if player.status == PlayerStatus.ACTIVE]

    def run_sim(self) -> None:
        while max(player.score for player in self.players) < 200:
        
            # Initial deal
            for player in self.players:
                player.hand.append(self.deck.draw_card())

            # Player turns
            while self.active_players:
                logger.debug(f"Current game state: {self.state}")
                for player in self.active_players:
                    action = player.hit_or_stand(self.state)
                    if action == PlayerAction.HIT:
                        card = self.deck.draw_card()
                        if card in player.hand:
                            player.status = PlayerStatus.BUSTED
                        player.hand.append(card)
                    elif action == PlayerAction.STAND:
                        player.status = PlayerStatus.STANDING

            # End of round cleanup
            for player in self.players:
                
                # Reset hands
                self.deck.discard_pile.extend(player.hand)
                player.hand.clear()

                # Reset status
                player.status = PlayerStatus.ACTIVE

        
if __name__ == "__main__":
    logger.info("Starting a new game simulation.")
    players = [Player(RandomStrategy()) for _ in range(4)]
    logger.debug(f"Initialized players: {[player.name for player in players]}")
    game = Game(*players)
    logger.debug("Game initialized.")
    game.run_sim()
    print(game.scoreboard)
