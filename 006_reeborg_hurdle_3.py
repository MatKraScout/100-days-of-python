# Day 6 Exercise: Reeborg's World (Hurdle 3)
# https://reeborg.ca/
# The functions move() and turn_left().
# The conditions front_is_clear() or wall_in_front(), at_goal(), and their negation.
# How to use a while loop and an if statement.

def turn_right():
    for i in range(3):
        turn_left()

def jump():
    turn_left()
    move()
    turn_right()
    move()
    turn_right()
    move()
    turn_left()
        
while not at_goal():
    if wall_in_front() == True:
        jump()
    else:
        move()
