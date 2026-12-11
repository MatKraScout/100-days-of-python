# Day 3 Exercise: Pizza order practice
print("WELCOME TO PYTHON PIZZA DELIVERIES!")

# Variables
size = input("What size pizza do you want? S, M or L: ")
pepperoni = input("Do you want pepperoni on your pizza? Y or N: ")
extra_cheese = input("Do you want extra cheese? Y or N: ")
bill = 0

# Select size
if size == "S":
    bill += 15
elif size == "M":
    bill = 20
elif size == "L":
    bill += 25
else:
    print("This chois is not fitting!")

# Select pepperoni
if pepperoni == "Y":
    if size == "S":
        bill += 2
    else:
        bill +=3

# Select extra cheese
if extra_cheese == "Y":
    bill += 1

# Final bill
print(f"Your order costs: €{bill}")