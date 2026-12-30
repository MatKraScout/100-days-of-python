import random

def start_game():
    start = input("Do you want to play a game of Blackjack? Type 'y' or 'n': ")
    if start == "y":
        blackjack()

def blackjack():
    # Invinite lists of cards
    lst_cards = [11, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 10, 10, 10]
    players_hand = []
    computers_hand = []

    # Function to pick a random card from list of cards
    def random_card(lst):
        """Get random values from cards by providing a list"""
        cards = random.choice(lst_cards)
        lst.append(cards)

    def final(player, computer):
        """Evaluates if player has won or lost the game and outputs final scores."""
        player_score = sum(player)
        computer_score = sum(computer)
        if player_score > computer_score and player_score <= 21:
            print("You win!")
            final_score(player=players_hand, computer=computers_hand)
        elif player_score > 21:
            print("You went over. You lose!")
            final_score(player=players_hand, computer=computers_hand)
            return
        else:
            final_score(player=players_hand, computer=computers_hand)

    def final_score(player, computer):
        """Output for final hands and scores."""
        print(f"Your final hand: {players_hand}, final score: {sum(players_hand)}")
        print(f"Computer's final hand: {computers_hand}, final score: {sum(computers_hand)}")

    # Initial player's hand
    for i in range(2):
        random_card(players_hand)

    # Computer's hand
    add_card_to_computers_hand = True
    while add_card_to_computers_hand:
        if sum(computers_hand) < 16:
            random_card(computers_hand)
        else: 
            add_card_to_computers_hand = False
            computers_hand

    print(f"Your initial cards: {players_hand}, current score: {sum(players_hand)}")
    print(f"Computer's first card: {computers_hand[0]}")

    add_card_to_players_hand = True

    while add_card_to_players_hand:
        if sum(players_hand) > 21:
            add_card_to_players_hand = False
            final(player=players_hand, computer=computers_hand)
            break
        else:
            add_card = input("Type 'y' to get another card, type 'n' to pass: ")
        if add_card == "y":
            random_card(players_hand)
            print(f"Your cards: {players_hand}, current score: {sum(players_hand)}")
            print(f"Computer's first card: {computers_hand[0]}")
        else:
            add_card_to_players_hand = False
            final(player=players_hand, computer=computers_hand)
    # final(player=players_hand, computer=computers_hand)
            
start_game()