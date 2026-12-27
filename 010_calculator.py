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

def calculator():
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
    continue_calculation = True
    n1 = float(input("What's the first number? "))

    while continue_calculation:
        for key in operations:
            print(key)
        
        operation_symbol = input("Pick an operation: ")
        n2 = float(input("What's the second number? "))
        result = operations[operation_symbol](n1, n2)
        
        print(f"{n1} {operation_symbol} {n2} = {result}")
        reuse_result = input(f"To continue with {result} type 'y', or 'n' to start a new calculation. To exit type 'e': ")

        if reuse_result == "y":
            n1 = result
        elif reuse_result == "n":
            print("\n" * 20)
            calculator()
        else:
            continue_calculation = False

calculator()
