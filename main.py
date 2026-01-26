from flip7sim.logger import get_logger, logging
from flip7sim.strategy import *
from flip7sim.player import Player
from flip7sim.game import Game

if __name__ == "__main__":
    logger = get_logger("main", level=logging.DEBUG)
    logger.info("Starting Flip7 Simulation")

    players = [
        Player(RandomStrategy()),
        Player(HitBelowNCardsStrategy(3)), 
        Player(HitUntilHighCardStrategy(11)),
        Player(HitIfPToBustStrategy(.2))
    ]

    game = Game(*players)
    game.run_sim()

    logger.info("Final Scoreboard:")
    for name, score in game.scoreboard:
        logger.info(f"{name}: {score} points")