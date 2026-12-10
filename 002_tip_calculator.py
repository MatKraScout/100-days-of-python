# Day 2 Exercise: Tip calculator
print("WELCOME TO THE TIP CALCULATOR!\n")
input_bill = input("What was the total bill? ")
split_bill = input("How many people to split the bill? ")
tip_bill = input("What percentage tip would you like to give? ")
total_bill = float(input_bill) + ((float(input_bill) * float(tip_bill) / 100))
number_of_people = int(split_bill)
print(f"Total bill including tip: €{total_bill:.2f}")
print(f"Each person should pay: €{total_bill / number_of_people:.2f}")