# Day 6 Exercise: Reeborg's World (Hurdle 4)
# https://reeborg.ca/
# The functions move() and turn_left().
# The conditions front_is_clear() or wall_in_front(), at_goal(), and their negation.
# How to use a while loop and an if statement.

def turn_right():
    for i in range(3):
        turn_left()
        
def get_up():
    turn_left()
    move()
    turn_right()
        
def get_over():
    steps = 0
    while wall_on_right():
        move()
        steps += 1
    turn_right()
    move()
    turn_right()
    if steps > 0:
        for step in range(steps):
            move()
            steps -= 1
        else:
            turn_left()
        
while not at_goal():
    if wall_in_front() == True:
        turn_left()
        get_over()
    else:
        move()
