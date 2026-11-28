import random
from my_utilities import typewrite
import os

intro_typewrite = "Welcome to Rock, Paper, Scissors!!!" 
round = 1
clear_screen= os.system('cls')
def rock_paper_scissors(round = 1):
    clear_screen
    choice = random.choice(["Rock","Paper","Scissors"])
    print("\n=================================")
    typewrite(intro_typewrite)
    print("=================================\n")

    typewrite("Greetings traveller...")
    typewrite(f"Lets Start the game of Rock, Paper, Scissors!!!")
    typewrite("Time to make your choice!!!")
    typewrite("Rock, Paper, or Scissors?\n")


    while True:
        guess = int(input("Type:\n1 = Rock\n2 = Paper\n3 = Scissors\n->"))

        # Player picks Rock
        if guess == 1:
           if choice == 'Rock':
               typewrite("It's a Draw!!!")
               typewrite(f"I picked {choice} aswell :|")
               break
           elif choice == 'Paper':
               typewrite("You Lose!!!")
               typewrite(f"I picked {choice} :(")
               break
           elif choice == 'Scissors':
               typewrite("You Win!!!")
               typewrite(f"I picked {choice} :)")
               break        
           
        # Player picks Paper      
        elif guess == 2:
           if choice == 'Rock':
               typewrite("You Win!!!")
               typewrite(f"I picked {choice} :)")
               break
           elif choice == 'Paper':
               typewrite("It's a Draw!!!")
               typewrite(f"I picked {choice} aswell :|")
               break
           elif choice == 'Scissors':
               typewrite("You Lose!!!")
               typewrite(f"I picked {choice} :(")
               break   
           break

        #Player picks Scissors
        elif guess == 3:
           if choice == 'Rock':
               typewrite("You Lose!!!")
               typewrite(f"I picked {choice}")
               break
           elif choice == 'Paper':
               typewrite("You Win!!! ")
               typewrite(f"I picked {choice} :)")
               break
           elif choice == 'Scissors':
               typewrite("It's a Draw!!!")
               typewrite(f"I picked {choice} aswell :|")
               break   
           break


rock_paper_scissors()


