def turn_right():
    for i in range(3):
        turn_left()

def close_window():
    turn_right()
    build_wall()
    turn_left()
    move()

move()
turn_right()
move()
while not at_goal():
    if wall_in_front():
        turn_left()
        move()
    elif wall_on_right() == False:
        close_window()
    else:
        move()
