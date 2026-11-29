import random

VALUES = {
    '2': 2,
    '3': 3,
    '4': 4,
    '5': 5,
    '6': 6,
    '7': 7,
    '8': 8,
    '9': 9,
    '10': 10,
    'J': 10,
    'Q': 10,
    'K': 10,
    'A': 11
}


class Shoe:
    
    def __init__(self, num_decks: int, infinite: bool) -> None:
        self.decks, self.infinite = num_decks, infinite
        self.shuffle()
        

    def shuffle(self) -> None:
        self.cards = list(VALUES) * 4 * self.decks
        random.shuffle(self.cards)


    def deal(self) -> str:
        if self.infinite:
            return random.choice(self.cards)
        if not self.cards:
            self.shuffle()
        return self.cards.pop()
    

class Hand:

    def __init__(self) -> None: 
        self.cards = []


    def add(self, card: int) -> None:
        self.cards.append(card)

    def value(self) -> tuple[int, int]:
        curr = sum(VALUES[card] for card in self.cards)
        aces = self.cards.count('A')

        while curr > 21 and aces:
            curr -= 10
            aces -= 1

        return curr, aces