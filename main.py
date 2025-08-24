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
L_or_R=input(" you are in a forest and there is a double pathway choose to go left or right  ")
if L_or_R=="left":
 swim_or_wait=(input("yay! passed it , you came across a river choose to swim or wait  "))
 if swim_or_wait== "wait":
     door=input("the waters of the river are pulled by an unknown entity and a massive mansion shows up with 3 various coloured doors RED BLUE YELLOW choose a door to open " )
     if door=="YELLOW":
         print("YAY!! you arrived at the tressure spot you won!!")
     elif door=="RED":
         print("you jumped into flames and died. YOU LOST")
     elif door=="BLUE":
         print("you drowned in the sea of death. YOU LOST")
     else:
         print("invalid input enter only 'RED' 'BLUE' 'YELLOW'" )
 elif swim_or_wait== "swim":
     print("blood sucking leeches sucked you up dry and you died. YOU LOST")
 else:
     print("wrong input entre only 'swim' or 'wait' ")
elif L_or_R=="right" :
    print("oh no! you chose the wrong pathway a mythical 30ft snake ate you up YOU LOST")
else:
    print("invalid input type 'left' or 'right'")


