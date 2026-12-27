print("""
 _____________________
|  _________________  |
| |              0. | |
| |_________________| |
|  ___ ___ ___   ___  |
| | 7 | 8 | 9 | | + | |
| |___|___|___| |___| |
| | 4 | 5 | 6 | | - | |
| |___|___|___| |___| |
| | 1 | 2 | 3 | | x | |
| |___|___|___| |___| |
| | . | 0 | = | | / | |
| |___|___|___| |___| |
|_____________________|
""")

def add(n1, n2):
    """This function takes two numbers as input and returns their sum."""
    return n1 + n2

def sub(n1, n2):
    """This function takes two numbers as input and returns their difference."""
    return n1 - n2

def mul(n1, n2):
    """This function takes two numbers as input and returns their product."""
    return n1 * n2

def div(n1, n2):
    """This function takes two numbers as input and returns their quotient."""
    return n1 / n2

operations = {
    "+": add,
    "-": sub,
    "*": mul,
    "/": div,
}

result = float(0)
n1 = float(input("What's the first number? "))
o = input("Pick an operation: +, -, *, /: ")
n2 = float(input("What's the second number? "))

result = operations[o](n1, n2)
print(result)