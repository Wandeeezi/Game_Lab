import time

#Function for printing statements on terminal as typewrite style

def typewrite(statement):

    for char in statement:
        print(char,end="",flush=True)
        time.sleep(0.08)
    print()


