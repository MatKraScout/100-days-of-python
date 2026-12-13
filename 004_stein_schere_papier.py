import random

print('''
*************************
* STEIN, SCHERE, PAPIER *
*************************
''')

gesture = ["Stein", "Schere", "Papier"]

your_choice = int(input("Wähle Stein (1), Schere (2) oder Papier (3): "))
computer_choice = random.randint(1, 3)

# https://asciiart.website/art/3276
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
image = [stone, scissors, paper]

if your_choice > 0 and your_choice < 4:
    print(f"Deine Wahl: {gesture[your_choice - 1]}")
    print(image[your_choice -1])
    print(f"Computer Wahl: {gesture[computer_choice - 1]}")
    print(image[computer_choice -1])
else:
    print("Diese Geste ist unzulässig! "
    "Probiere es noch einmal.")

if your_choice == computer_choice:
    print("Unentschieden!")
elif (
     (your_choice == 1 and computer_choice == 2) or 
     (your_choice == 2 and computer_choice == 3) or 
     (your_choice == 3 and computer_choice == 1)
     ):
    print("Du hast gewonnen!")
else:
    print("Du hast verloren!")