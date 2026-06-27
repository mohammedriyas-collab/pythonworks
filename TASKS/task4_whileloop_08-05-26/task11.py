"""
11. Guess the Number Game
    System sets a number (e.g., 7). User keeps
      guessing until correct. Show number of attempts.
"""

import random

db_number=random.randint(1,3)

attempt_count= 0
number=int(input("enter the number:"))

while(True):
    if attempt_count == 3:
        print("failde to guess the number ")
        break
    attempt_count+=1

    
    if number == db_number:

        print("you won")
        

        break
    else:
        print("try again")
        number=int(input("enter the number:"))
     
