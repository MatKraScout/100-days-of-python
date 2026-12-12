import random

print('''
*************************
* STEIN, SCHERE, PAPIER *
*************************
''')

gesture = ["Stein", "Schere", "Papier"]

your_choice = input("Wähle Stein (1), Schere (2) oder Papier (3): ")
computer_choice = random.randint(1, 3)

print(f"Deine Wahl: {gesture[int(your_choice) - 1]}")
print(f"Computer Wahl: {gesture[int(computer_choice) - 1]}")

# if your_choice == computer_choice:
#     print("Unentschieden!")
if your_choice == 1 and computer_choice == 2:
    print("Du hast gewonnen!")
elif your_choice == 2 and computer_choice == 3:
    print("Du hast gewonnen!")
elif your_choice == 3 and computer_choice == 1:
    print("Du hast gewonnen!")
else:
    print("Der Computer hat gewonnen!")