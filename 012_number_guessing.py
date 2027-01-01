import random

# TODO: Print logo and "Welcome to the Number Guessing Game!

logo = """
   _____                       _   _            _   _                 _               
  / ____|                     | | | |          | \ | |               | |              
 | |  __ _   _  ___  ___ ___  | |_| |__   ___  |  \| |_   _ _ __ ___ | |__   ___ _ __ 
 | | |_ | | | |/ _ \/ __/ __| | __| '_ \ / _ \ | . ` | | | | '_ ` _ \| '_ \ / _ \ '__|
 | |__| | |_| |  __/\__ \__ \ | |_| | | |  __/ | |\  | |_| | | | | | | |_) |  __/ |   
  \_____|\__,_|\___||___/___/  \__|_| |_|\___| |_| \_|\__,_|_| |_| |_|_.__/ \___|_|   
"""

print(logo)
print("Welcome to the Number Guessing Game!")

# TODO: Print "I am thinking of a number between 1 and 100." Input: "Choose a difficulty. Type 'easy' or 'hard'".
    # Define variable for random_number that needs to be guessed and get a number between 1 and 100
    # Create a variable 'attempts' and define it to 5 for 'hard' and 10 for 'easy'

random_number = random.randint(1, 100)
attempts = 0
guess = 0
difficulty = ""
game_over = False

print("I am thinking of a number between 1 and 100.")
difficulty = input("Choose a difficulty. Type 'easy' or 'hard': ")

if difficulty == "easy":
    attempts = 10
else:
    attempts = 5

# TODO: "You have {attempts} remaining to guess the number."
print(f"You have {attempts} remaining to guess the number.")

while not game_over:
    
    # TODO: Input: "Make a guess: " / check the guess
    # If the input equals to the random_number print "You got it! The answer was {random_number}"
    # If the input is lower than random_number print "Too low.", "Guess again.", "You have {attempts} remaining to guess the number."
    # If the input is higher than random_number print "Too High.", "Guess again.", "You have {attempts} remaining to guess the number."

    guess = int(input(" Make a guess: "))

    if guess != random_number and attempts == 1:
        print("You've run out of guesses. Refresh the page to run again.")
        game_over = True
    elif guess == random_number:
        print(f"You got it! The answer was {random_number}")
        game_over = True
    elif guess < random_number and attempts > 0:
        print("Too low.") 
        print("Guess again.")
        attempts -= 1
        print(f"You have {attempts} remaining to guess the number.")
    else:
        print("Too high.") 
        print("Guess again.")
        attempts -= 1
        print(f"You have {attempts} remaining to guess the number.")