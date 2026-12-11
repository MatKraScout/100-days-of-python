# Startscreen (https://ascii.co.uk/art/treasuremap)
print('''

                   WELCOME TO TREASURE ISLAND!
                   Can you find the treasure?
 ____________________________________________________________________/
 |~ ~~ ~~~ ~ ~ ~~~ ~ _____.----------._ ~~~  ~~~~ ~~   ~~  ~~~~~ ~~~~|
 |  _   ~~ ~~ __,---'_       "         `. ~~~ _,--.  ~~~~ __,---.  ~~|
 | | \___ ~~ /      ( )   "          "   `-.,' (') \~~ ~ (  / _\ \~~ |
 |  \    \__/_   __(( _)_      (    "   "     (_\_) \___~ `-.___,'  ~|
 |~~ \     (  )_(__)_|( ))  "   ))          "   |    "  \ ~~ ~~~ _ ~~|
 |  ~ \__ (( _( (  ))  ) _)    ((     \\//    " |   "    \_____,' | ~|
 |~~ ~   \  ( ))(_)(_)_)|  "    ))    //\\ " __,---._  "  "   "  /~~~|
 |    ~~~ |(_ _)| | |   |   "  (   "      ,-'~~~ ~~~ `-.   ___  /~ ~ |
 | ~~     |  |  |   |   _,--- ,--. _  "  (~~  ~~~~  ~~~ ) /___\ \~~ ~|
 |  ~ ~~ /   |      _,----._,'`--'\.`-._  `._~~_~__~_,-'  |H__|  \ ~~|
 |~~    / "     _,-' / `\ ,' / _'  \`.---.._          __        " \~ |
 | ~~~ / /   .-' , / ' _,'_  -  _ '- _`._ `.`-._    _/- `--.   " " \~|
 |  ~ / / _-- `---,~.-' __   --  _,---.  `-._   _,-'- / ` \ \_   " |~|
 | ~ | | -- _    /~/  `-_- _  _,' '  \ \_`-._,-'  / --   \  - \_   / |
 |~~ | \ -      /~~| "     ,-'_ /-  `_ ._`._`-...._____...._,--'  /~~|
 | ~~\  \_ /   /~~/    ___  `---  ---  - - ' ,--.     ___        |~ ~|
 |~   \      ,'~~|  " (o o)   "         " " |~~~ \_,-' ~ `.     ,'~~ |
 | ~~ ~|__,-'~~~~~\    \"/      "  "   "    /~ ~~   O ~ ~~`-.__/~ ~~~|
 |~~~ ~~~  ~~~~~~~~`.______________________/ ~~~    |   ~~~ ~~ ~ ~~~~|
 |____~jrei~__~_______~~_~____~~_____~~___~_~~___~\_|_/ ~_____~___~__|
 |___________________________________________________________________/
''')
      
# The game
cross_road = input("You're at a a cross road. Will you move 'left' or 'right'? ")
if cross_road == "left" or cross_road == "Left":
    print("Oh no, there was a trap! GAME OVER!")
elif cross_road == "right" or cross_road == "Right":
    print("Super!")
    river = input("You're now at a river. Will you 'swim' or 'wait' for the boat? ")
    if river == "swim" or river == "Swim":
        print("Piranhas! GAME OVER!")
    elif river == "wait" or river == "Wait":
        treasure = input("Congratulations! Just one step to go. There are three doors. Do you want to open the 'blue', 'green' or 'yellow' door? ")
        if treasure == "blue" or treasure == "Blue":
            print("Booby-trap! GAME OVER!")
        elif treasure == "green" or treasure == "Green":
            print("Oh no, a bear! GAME OVER!")
        elif treasure == "yellow" or treasure == "Yellow":
            print("Super! There is the treasure! You found it!")
        else:
            print("This is not an option. GAME OVER!")
    else:
        print("Really? GAME OVER!")
else:
    print("Bad idea! GAME OVER!")
