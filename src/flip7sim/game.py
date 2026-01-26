from dataclasses import dataclass
from flip7sim.player import Player
from flip7sim.util import GameState, PlayerAction, PlayerStatus, PlayerState, RoundResult, PlayerRoundResult, GameResult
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
        self.round = 0

    @property
    def state(self) -> GameState:
        playerstates = [player.state for player in self.players]
        return GameState(playerstates, self.deck.cards.copy(), self.round)
    
    @property
    def scoreboard(self) -> list[tuple[str, int]]:
        return [(player.name, player.score) for player in self.players]
    
    @property
    def round_results(self) -> str:
        return tabulate([[player.name, player.score, player.hand, player.status] for player in self.players], headers=["Player", "Score", "Hand", "Status"])
    
    @property
    def active_players(self) -> list[Player]:
        return [player for player in self.players if player.status == PlayerStatus.ACTIVE]

    def run_sim(self) -> GameResult:
        round_results: list[RoundResult] = []
        while max(player.score for player in self.players) < 200:
            self.round += 1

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

            round_result = RoundResult(
                round_number=self.round,
                player_results=[
                    PlayerRoundResult(
                        player_id=i,
                        player_name=player.name,
                        strategy_name=player.strategy.name,
                        score=player.score,
                        hand=player.hand.copy(),
                        status=player.status
                    )
                    for i, player in enumerate(self.players)
                ]
            )
            round_results.append(round_result)
            logger.info(f'Completed round {self.round}:\n{round_result.print_table()}')

            # End of round cleanup
            for player in self.players:
                
                # Reset hands
                self.deck.discard_pile.extend(player.hand)
                player.hand.clear()

                # Reset status
                player.status = PlayerStatus.ACTIVE

        winner = max(self.players, key=lambda p: p.score)
        logger.info(f'Game over! Winner is {winner.name} with score {winner.score}.')

        return GameResult(round_results=round_results)

        
if __name__ == "__main__":
    logger.info("Starting a new game simulation.")
    players = [
        Player(HitUntilNAboveHighCardsStrategy(2, 10)),
        Player(HitBelowNCardsStrategy(3)),
        Player(HitUntilHighCardStrategy(11)),
        Player(HitBelowNPointsStrategy(30))
    ]
    logger.debug(f"Initialized players: {[player.name for player in players]}")
    game = Game(*players)
    logger.debug("Game initialized.")
    gameresult = game.run_sim()
    logger.info("Game simulation completed.")
    logger.info(f'Final Scores: {gameresult.final_scores}')
    logger.info(f'Winner: {gameresult.winner[0]} with score {gameresult.winner[1]}')
    logger.info(f'Statistics:\n{gameresult.print_player_statistics}')