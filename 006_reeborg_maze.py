'''
LOST IN A MAZE
Reeborg was exploring a dark maze and the battery in its flashlight ran out.

Write a program using an if/elif/else statement so Reeborg can find the exit. 
The secret is:
- to have Reeborg follow along the right edge of the maze
- turning right if it can
- going straight ahead if it can’t turn right
- or turning left as a last resort.

What you need to know
The functions move() and turn_left().
Either the test front_is_clear() or wall_in_front(), right_is_clear() or wall_on_right(), and at_goal().
How to use a while loop and if/elif/else statements.
It might be useful to know how to use the negation of a test (not in Python).
'''

def turn_right():
    for i in range(3):
        turn_left()

while not at_goal():
    if wall_on_right() == False:
        turn_right()
        move()
    elif wall_on_right() == True and wall_in_front() == False:
        move()
    else:
        turn_left()
