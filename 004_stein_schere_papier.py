import random

print('''
*************************
* STEIN, SCHERE, PAPIER *
*************************
''')

gesture = ["Stein", "Schere", "Papier"]

your_choice = input("Wähle Stein (1), Schere (2) oder Papier (3): ")
computer_choice = random.randint(1, 3)
your_choice = int(your_choice)
computer_choice = int(computer_choice)

stone = """
      _______
  ---'   ____)
        (_____)
        (_____)
        (____)
  ---.__(___)
"""
scissors = """
      _______
  ---'   ____)____
            ______)
         __________)
        (____)
  ---.__(___)
"""
paper = """
      _______
  ---'   ____)____
            ______)
            _______)
           _______)
  ---.__________)
"""

if your_choice > 0 and your_choice < 4:
    print(f"Deine Wahl: {gesture[your_choice - 1]}")
    if your_choice == 1:
        print(stone)
    elif your_choice == 2:
        print(scissors)
    else:
        print(paper)
    print(f"Computer Wahl: {gesture[computer_choice - 1]}")
    if computer_choice == 1:
        print(stone)
    elif computer_choice == 2:
        print(scissors)
    else:
        print(paper)
else:
    print("Diese Geste ist unzulässig!"
    "Probiere es noch einmal.")

if your_choice == computer_choice:
    print("Unentschieden!")
elif your_choice == 1 and computer_choice == 2:
    print("Du hast gewonnen!")
elif your_choice == 2 and computer_choice == 3:
    print("Du hast gewonnen!")
elif your_choice == 3 and computer_choice == 1:
    print("Du hast gewonnen!")
else:
    print("Der Computer hat gewonnen!")