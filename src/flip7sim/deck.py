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