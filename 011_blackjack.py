import random

def start_game():
    start = input("Do you want to play a game of Blackjack? Type 'y' or 'n': ")
    if start == "y":
        blackjack()

def blackjack():
    # Invinite list of cards
    lst_cards = [11, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 10, 10, 10]

    # Function to pick a random card from list of cards
    def random_card(lst):
        """get random values from cards by providing a list"""
        cards = random.choice(lst_cards)
        lst.append(cards)

    def score(lst):
        """get the score of the cards"""
        for i in lst:
            score += i
        # score = sum(lst)

    # Initial players hand
    players_hand = []
    for i in range(2):
        random_card(players_hand)

    # Initial computer's hand
    computers_hand = []
    for i in range(2):
        random_card(computers_hand)

    computers_first = computers_hand[1]
    print(f"Your cards: {players_hand}")
    print(f"Computer's first card: {computers_first}")

    add_card_to_hand = True
    add_card = input("Type 'y' to get another card, type 'n' to pass: ")

    while add_card_to_hand:
        # Ask if player wants another card
        if add_card == "y":
            random_card(players_hand)
            print(f"Your cards: {players_hand}")
            print(score(players_hand))
        else:
            add_card_to_hand = False


    print(f"Your cards: {players_hand}")
    print(score(players_hand))
    print(f"Computer's cards: {computers_hand}")

start_game()

