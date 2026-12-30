import random

def start_game():
    start = input("Do you want to play a game of Blackjack? Type 'y' or 'n': ")
    print("\n")
    if start == "y":
        blackjack()

def blackjack():
    print("\n" * 20)
    print("""
            88          88                       88        88                       88         
            88          88                       88        ""                       88         
            88          88                       88                                 88         
            88,dPPYba,  88 ,adPPYYba,  ,adPPYba, 88   ,d8  88 ,adPPYYba,  ,adPPYba, 88   ,d8   
            88P'    "8a 88 ""     `Y8 a8"     "" 88 ,a8"   88 ""     `Y8 a8"     "" 88 ,a8"    
            88       d8 88 ,adPPPPP88 8b         8888[     88 ,adPPPPP88 8b         8888[      
            88b,   ,a8" 88 88,    ,88 "8a,   ,aa 88`"Yba,  88 88,    ,88 "8a,   ,aa 88`"Yba,   
            8Y"Ybbd8"'  88 `"8bbdP"Y8  `"Ybbd8"' 88   `Y8a 88 `"8bbdP"Y8  `"Ybbd8"' 88   `Y8a  
                                                          ,88                                  
                                                        888P" 
        """)
 
    # Invinite lists of cards
    lst_cards = [11, 2, 3, 4, 5, 6, 7, 8, 9, 10, 10, 10, 10]
    players_hand = []
    computers_hand = []

    # Function to pick a random card from list of cards
    def random_card(lst):
        """Get random values from cards by providing a list"""
        cards = random.choice(lst_cards)
        lst.append(cards)

    def ace(lst):
        for i in range(len(lst)):
            if lst[i] == 11 and sum(lst) > 21:
                lst[i] = 1
                return lst

    def final(player, computer):
        """Evaluates if player has won or lost the game and outputs final scores."""
        player_score = sum(player)
        computer_score = sum(computer)
        if player_score > 21:
            final_score(player=players_hand, computer=computers_hand)
            print("You went over. You lose!\n")
            start_game()
        elif computer_score > 21 and player_score <= 21:
            final_score(player=players_hand, computer=computers_hand)
            print("Opponent went over! You win!\n")
            start_game()
        elif player_score > computer_score and player_score <= 21:
            final_score(player=players_hand, computer=computers_hand)
            print("You win!\n")
            start_game()
        elif player_score < computer_score and player_score <= 21:
            final_score(player=players_hand, computer=computers_hand)
            print("You lose!\n")
            start_game()
        elif player_score == computer_score and computer_score <= 21:
            final_score(player=players_hand, computer=computers_hand)
            print("Draw!\n")
            start_game()
        else:
            final_score(player=players_hand, computer=computers_hand)
            start_game()

    def final_score(player, computer):
        """Output for final hands and scores."""
        print(f"Your final hand: {players_hand}, final score: {sum(players_hand)}")
        print(f"Computer's final hand: {computers_hand}, final score: {sum(computers_hand)}\n")

    # Initial player's hand
    for i in range(2):
        random_card(players_hand)

    # Computer's hand
    add_card_to_computers_hand = True
    while add_card_to_computers_hand:
        if sum(computers_hand) < 16:
            random_card(computers_hand)
            ace(computers_hand)
        else: 
            add_card_to_computers_hand = False
            computers_hand

    print(f"Your initial cards: {players_hand}, current score: {sum(players_hand)}")
    print(f"Computer's first card: {computers_hand[0]}")
    print("\n")

    add_card_to_players_hand = True

    while add_card_to_players_hand:
        if sum(players_hand) > 21:
            add_card_to_players_hand = False
            final(player=players_hand, computer=computers_hand)
            break
        else:
            add_card = input("Type 'y' to get another card, type 'n' to pass: ")
            print("\n")
        if add_card == "y":
            random_card(players_hand)
            ace(players_hand)
            print(f"Your cards: {players_hand}, current score: {sum(players_hand)}")
            print(f"Computer's first card: {computers_hand[0]}")
            print("\n")
        else:
            add_card_to_players_hand = False
            final(player=players_hand, computer=computers_hand)
    # final(player=players_hand, computer=computers_hand)
            
start_game()