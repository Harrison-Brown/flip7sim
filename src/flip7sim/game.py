from dataclasses import dataclass
from flip7sim.player import Player
from flip7sim.util import GameState, PlayerAction, PlayerStatus, PlayerState
from flip7sim.strategy import RandomStrategy, HitUntilHighCardStrategy, HitBelowNCardsStrategy, HitBelowNPointsStrategy, HitUntilNAboveHighCardsStrategy
from flip7sim.logger import get_logger
import random
from tabulate import tabulate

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
    def round_results(self) -> str:
        
        return tabulate([[player.name, player.score, player.hand, player.status] for player in self.players], headers=["Player", "Score", "Hand", "Status"])
    
    @property
    def active_players(self) -> list[Player]:
        return [player for player in self.players if player.status == PlayerStatus.ACTIVE]

    def run_sim(self) -> None:
        round_number = 0
        while max(player.score for player in self.players) < 200:
            round_number += 1

            # Initial deal
            for player in self.players:
                player.hand.append(self.deck.draw_card())

            # Player turns
            while self.active_players:

                for player in self.active_players:
                    action = player.hit_or_stand(self.state)
                    if action == PlayerAction.HIT:
                        card = self.deck.draw_card()
                        if card in player.hand:
                            player.status = PlayerStatus.BUSTED
                        player.hand.append(card)
                    elif action == PlayerAction.STAND:
                        player.status = PlayerStatus.STANDING
            logger.debug(f"Round {round_number} Results:\n{self.round_results}")

            # End of round cleanup
            for player in self.players:
                
                # Reset hands
                self.deck.discard_pile.extend(player.hand)
                player.hand.clear()

                # Reset status
                player.status = PlayerStatus.ACTIVE

        
if __name__ == "__main__":
    logger.info("Starting a new game simulation.")
    players = [
        Player(HitUntilNAboveHighCardsStrategy(2, 10)),
        # Player(HitBelowNCardsStrategy(4)),
        # Player(HitBelowNCardsStrategy(3)),
        # Player(HitUntilHighCardStrategy(11)),
        # Player(HitBelowNPointsStrategy(30))
    ]
    logger.debug(f"Initialized players: {[player.name for player in players]}")
    game = Game(*players)
    logger.debug("Game initialized.")
    game.run_sim()