# IMPORT
import random

# LIST OF WORDS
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

lifes = 6

# WORD SELECTION
random_word = random.choice(wizarding_world_hangman)
selected_word = list(random_word)
hidden_word = ["_"] * len(selected_word)


print(random_word)
print(len(random_word))

print(*selected_word)
print(*hidden_word)
