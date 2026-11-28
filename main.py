import random
import os
import time
import sys
from Guessing_Game import run

inSession = True
clear_screen = os.system('cls')
intro_typewrite = "\nWelcome to the Game Lab....\nPlease Type a Number from the Menu!!!"

def main():
        
    while(True):

        #Clears the output 
        clear_screen
        #The Menu
        print("\n=== MAIN MENU ===")
        print("1. Play Guessing Game")
        print("2. Play Rock, Paper, Scissors")
        print("3. Play Dice Rolling Simulator")
        print("4. Play Hangman")
        print("5. Quit")
        
        #I wanna have the blinking effect like typewriting
        for char in intro_typewrite:
            print(char,end="",flush=True)
            time.sleep(0.08)
        print()

        


        choice = int(input("->"))



        if choice == 1:
            print("Let the Guessing Begin....")
            #Run Guessing Game
            run()

            break
        elif choice == 2:
            print("Lets Rock......")
            #Run Rock Paper Scissors
            break
        elif choice == 3:
            print("Time to Gamble...")
            #Run Roll the Dice Game
            break
        elif choice == 4:
            print("Just do it...")
            #Run Suicide Squad
            break

        elif choice == 5:
            #Our Actual Breakpoint - End the Game
            break
    print("Thank you for coming traveller!!!")


main()

