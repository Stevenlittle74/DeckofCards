import random


class Card:
    def __init__(self, rank, suit):
        self.rank = rank
        self.suit = suit

    def __str__(self):
        return f"{self.rank} of {self.suit}"



class Deck:
    def __init__(self):
        ranks = ["2", "3", "4", "5", "6", "7", "8", "9", "10",
                 "Jack", "Queen", "King", "Ace"]
        suits = ["Hearts", "Diamonds", "Clubs", "Spades"]

        
        self.deck = [Card(rank, suit) for suit in suits for rank in ranks]

    def shuffle(self):
        random.shuffle(self.deck)

    def deal(self, num_cards=1):
        """Deal a number of cards from the deck."""
        dealt_cards = []
        for _ in range(num_cards):
            if self.deck:  
                dealt_cards.append(self.deck.pop())
        return dealt_cards

    def count(self):
        """Return number of cards left in the deck."""
        return len(self.deck)



if __name__ == "__main__":
    my_deck = Deck()
    print("Initial deck count:", my_deck.count())

    my_deck.shuffle()
    print("Deck shuffled!")

    hand = my_deck.deal(5)
    print("Dealt hand:")
    for card in hand:
        print(card)

    print("Remaining deck count:", my_deck.count())

    
    input("\nGood luck! Press any key to continue...")
