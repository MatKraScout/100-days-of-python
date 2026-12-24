# IMPORT
import random
from hangman_ascii import stages, logo

# VARIABLES
wizarding_world_hangman = [
    "Expelliarmus",
    "Hogwarts",
    "Patronus",
    "Quidditch",
    "Butterbier",
    "Alohomora",
    "Dementor",
    "Hippogreif",
    "Zauberstab",
    "Winkelgasse",
    "Horkrux",
    "Irrwicht",
    "Niffler",
    "Portschlüssel",
    "Auroren",
    "Voldemort",
    "Askaban",
    "Denkarium",
    "Gryffindor",
    "Flohpulver"
]

hearts = ["❤️"] * 6
skull = "💀"
lifes = len(hearts)

# LOGO
print("Welcome to the Wizarding World Hangman!")
print(logo)

# WORD SELECTION

random_word = random.choice(wizarding_world_hangman)
selected_word = list(random_word.upper())
hidden_word = ["_"] * len(selected_word)

# LETTER INPUT & CHECKING

while lifes > 0 and "_" in hidden_word:
    print("\n" + " ".join(hidden_word))
    print(" ".join(hearts))
    letter = input("Guess a letter: ").upper()

    for i in range(len(selected_word)):
        if letter == selected_word[i]:
            hidden_word[i] = letter

    for i in range(len(hearts)):
        if letter not in selected_word:
            hearts[lifes - 1] = skull
            # hearts.pop()
            lifes -= 1
            break

# END OF GAME

if lifes == 0:
    print(*hearts)
    print("\n💀 GAME OVER! 💀") 
    print("Du hast verloren! Das Wort war:", *selected_word)
else:
    print(f"\nCONGRATULATIONS! Du hast gewonnen! Das Wort war:", *selected_word)
    print(f"Du hattest {lifes} Leben übrig!")
