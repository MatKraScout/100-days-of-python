# Day 6 Exercise: Reeborg's World (Around 1)
# https://reeborg.ca/
# The functions move(), turn_left(), and put().
# Either the test front_is_clear() or wall_in_front(), and object_here().
# How to use a while or a repeat/for loop and an if statement.
# It might be useful to know how to use the negation of a test (not in Python).

def walk():
    while not object_here():
        if front_is_clear():
            move()
        else:
            turn_left()

put()
move()
walk()
