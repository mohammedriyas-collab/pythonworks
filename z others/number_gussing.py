
import random

db_number=random.randint(1,5)

attempt_count = 0

while(True):
    if attempt_count == 3:

        print("failed to guess number")

        break
    attempt_count = attempt_count + 1

    number = int(input("guess the number"))

    if number == db_number:

        print("won !!")

        break
    print("try again")



 