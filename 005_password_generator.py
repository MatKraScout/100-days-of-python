import random

# Lists
letters_lower = ['a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i', 'j', 'k', 'l', 'm', 'n', 'p', 'q', 'r', 's', 't', 'u', 'v', 'w', 'x', 'y', 'z']
numbers = ['1', '2', '3', '4', '5', '6', '7', '8', '9']
symbols = ['!', '#', '$', '%', '&', '(', ')', '*', '+', '-', '@']

letters_upper = []
for upper_case in letters_lower:
    letters_upper.append(upper_case.upper())
letters = letters_lower + letters_upper

idx_letters = len(letters) - 1
idx_numbers = len(numbers) - 1
idx_symbols = len(symbols) - 1

print("Welcome to the PyPassword Generator!")
nr_letters = int(input("How many letters would you like in your password? \n"))
nr_symbols = int(input(f"How many symbols would you like? \n"))
nr_numbers = int(input(f"How many numbers would you like? \n"))

# Lists for collecting pasword characters
letters_to_pw = []
symbols_to_pw = []
numbers_to_pw = []

# Randimized selection of characters by category
if nr_letters > 0:
    for pw_letters in range (1, nr_letters + 1):
        pw_letters = letters[random.randint(1, idx_letters)]
        letters_to_pw.append(pw_letters)
 
if nr_symbols > 0:
    for pw_symbols in range (1, nr_symbols + 1):
        pw_symbols = symbols[random.randint(1, idx_symbols)]
        symbols_to_pw.append(pw_symbols)

if nr_numbers > 0:
    for pw_numbers in range (1, nr_numbers + 1):
        pw_numbers = numbers[random.randint(1, idx_numbers)]
        numbers_to_pw.append(pw_numbers)

# Create final randomized password 
password = letters_to_pw + symbols_to_pw + numbers_to_pw
random.shuffle(password)
print("Your password:")
print(*password)