#Modules
import random

#Variables
done = False

player_miles = 0
player_thirst = 0
player_tiredness = 0
alien_distance_behind = 20
drinks = 3

#Loop
while done == False:
    print( "Dashboard ----------------------\n"
    "A. Drink from your water bottle.\n"
    "B. Speed up at moderate speed.\n"
    "C. Speed up at full speed.\n"
    "D. Rest.\n"
    "E. Status check.\n"
    "Q. Quit.\n")
    
    user_input = input("What would you like to do ").upper()
    
    #If Statements
    if user_input == "Q":
        break
    elif user_input == "E":
        print("Miles traveled: ", player_miles)
        print("Drinks in water bottle: ", drinks)
        print("The aliens are", alien_distance_behind, "miles behind you.")    
    elif user_input == "D":
        player_tiredness = 0
        print("You are well rested and ready to continue flying the UFO")
        alien_distance_behind -= random.randint(7,14)
    elif user_input == "A":
        drinks -= 1
        print("You drank from your water bottle!")
        player_thirst = 0
    elif drinks <= 0:
        print("You are out of water!")
    elif user_input == "B":
        mile_increase =  random.randint(5,12)
        print("You traveled", mile_increase, "miles.")
        mile_increase += player_miles
        player_thirst += 0.5
        player_tiredness += 1

    if alien_distance_behind <= 0:
        print("The aliens have caught up to you!")
        break


