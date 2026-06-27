""" Guess the Number Game
    System sets a number (e.g., 7). User keeps guessing until correct.
      Show number of attempts.
"""



import random

db_number=random.randint(1,10)

attempt_count = 0 

while(True):

    if attempt_count == 3:

        print("failde to guess number")
        break
    
    attempt_count +=1
    
    number = int(input("enter th enumber"))

    if number == db_number:
        print("you won!!")

        break
    print("try again")