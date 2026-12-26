# Day 9 Exercise: Secret Auction Program
import os

print("Welcome to the secret auction program.\n")

# Initialize an empty dictionary to store bids
bids = {}

def clear_screen():
    # Clear the terminal screen based on OS
    os.system('cls' if os.name == 'nt' else 'clear')

def find_highest_bidder(bids_dict):
    highest_bid = 0
    winner = ""
    for bidder in bids_dict:
        bid_amount = bids_dict[bidder]
        if bid_amount > highest_bid:
            highest_bid = bid_amount
            winner = bidder
    print(f"The winner is {winner} with a bid of €{highest_bid}.")

# Loop to collect bids from users
while True:
    name = input("What is your name? ")
    bid = int(input("What is your bid? €"))
    bids[name] = bid
    # Clear the terminal screen based on OS
    clear_screen()
    # print("Screen has been cleared!")

    rerun = input("Type 'yes' if you want to go again. Otherwise type 'no'.\n").lower()
    if rerun != "yes":
        find_highest_bidder(bids_dict = bids)
        break