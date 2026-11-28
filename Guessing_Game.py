import time
import random
from  my_utilities import typewrite
import os

intro_typewrite = "Welcome to the Guessing Game!!!" 
in_game = True
round = 1
clear_screen = os.system('cls')
def run(round=1):
    clear_screen
    rand_num = random.randint(0,5 * round)
    print("\n=================================")
    typewrite(intro_typewrite)
    print("=================================\n")


    typewrite("Greetings traveller...")
    typewrite(f"Theres a number that im thinking of between 0 and {5*round}...")
    typewrite("Do you think you could guess the number?")
    typewrite("Let's find out!\n")

    while True:
        
        print(f"Round {round} :")
        guess = int(input("What is your guess?\n->"))
        attempt =1
        try_again = 0

        if guess < rand_num:
            ####If guess is too low
            typewrite("So Close, but thats too low!!!")
            typewrite("Try again??\n")
            try_again = int(input("1 - Yes -> 2 - No\n"))
            if try_again == 1:
                run(round)
            elif try_again == 2:
                typewrite("Thank you for joining us!!!")
                #in_game = False
                break
            break

        elif guess > rand_num:
            ####If guess is too high
            typewrite("Maybe abit lower then you'd be correct!!!")
            typewrite("So Close, but thats too low!!!")
            typewrite("Try again??\n")
            try_again = int(input("1 - Yes -> 2 - No\n"))
            if try_again == 1:
                run(round)
            elif try_again == 2:
                typewrite("Thank you for joining us!!!")
                #in_game = False
                break
 
        else:
            typewrite("Congratulations!!!!!\nYou won the first round, now lets make it abit harder")
            typewrite("Do you want to try the next round??\n")
            try_again = int(input("1 - Yes -> 2 - No\n"))
            if try_again == 1:
                run(round + 1)
            elif try_again == 2:
                typewrite("Thank you for joining us!!!")
                #in_game = False
                break