"""
snake : 1
water : 2
gun   : 3
"""

import random

computer = random.choice([1,2,3])

while True:
    n = input("enter your chooice [W] , [G] , [S] :")

    dict = {
        "s" : 1,
        "w" : 2,
        "g" : 3
    }

    revdict = {
        1 : "snake",
        2 : "water",
        3 : "gun"
    }

    print(f"computer choose {revdict[computer]} ,\n you choose {revdict[dict[n]]}") 

    you = dict[n]

    if (computer == you):
        print("game has been drawn") 

    elif (computer == 1 and you == 2):
        print("you win")

    elif (computer == 1 and you == 3):
        print("you loose")

    elif (computer == 2 and you == 1):
        print("you loose")

    elif (computer == 2 and you == 3):
        print("you win")

    elif (computer == 3 and you == 1):
        print("you win")

    elif (computer == 3 and you == 2):
        print("you loose")

    else:
        print("something went wrong")                               

