print(r'''
*******************************************************************************
          |                   |                  |                     |
 _________|________________.=""_;=.______________|_____________________|_______
|                   |  ,-"_,=""     `"=.|                  |
|___________________|__"=._o`"-._        `"=.______________|___________________
          |                `"=._o`"=._      _`"=._                     |
 _________|_____________________:=._o "=._."_.-="'"=.__________________|_______
|                   |    __.--" , ; `"=._o." ,-"""-._ ".   |
|___________________|_._"  ,. .` ` `` ,  `"-._"-._   ". '__|___________________
          |           |o`"=._` , "` `; .". ,  "-._"-._; ;              |
 _________|___________| ;`-.o`"=._; ." ` '`."\ ` . "-._ /_______________|_______
|                   | |o ;    `"-.o`"=._``  '` " ,__.--o;   |
|___________________|_| ;     (#) `-.o `"=.`_.--"_o.-; ;___|___________________
____/______/______/___|o;._    "      `".o|o_.--"    ;o;____/______/______/____
/______/______/______/_"=._o--._        ; | ;        ; ;/______/______/______/_
____/______/______/______/__"=._o--._   ;o|o;     _._;o;____/______/______/____
/______/______/______/______/____"=._o._; | ;_.--"o.--"_/______/______/______/_
____/______/______/______/______/_____"=.o|o_.--""___/______/______/______/____
/______/______/______/______/______/______/______/______/______/______/_____ /
*******************************************************************************
''')
print("Welcome to Treasure Island.")
print("Your mission is to find the treasure.")
direction =input('You are at a crossroad,Where Do you want to go? Type "left" or "right" .')
if direction=="left":
    print("you reach near lake ")
    action=input('What Do you Want To Do? "swim" or "wait"')
    if action=="swim":
     print("You got eaten by crocodile ;Game over!!!!!")
    elif action=="wait":
        print("Three Doors Appear")
        door=input('Which Door do you want to go? Type "Blue" or "Red" or"Yellow".' )
        if door=="Yellow":
         print("You found the treasure; You won !!!!!!!!! ")
        elif door=="Red":
         print("You Enter Room Filled With Snake;Game Over!!!!! ")
        elif door=="Blue":
         print("You Enter Room Filled With Tigers;Game Over!!!! ")
elif direction=="right":
 print("You got lost in Jungle;Game Over!!!!!!")
