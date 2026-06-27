"""3. Sum Until Zero
   Ask the user to enter numbers continuously. 
   Stop when they enter 0 and print the total sum.
   """
number = int(input("enter the number:"))

total = 0

while(True):
    if number != 0:
        total=total+number
        number = int(input("enter the number:"))
    else:
        break
print("total sum (until 0 ) = ",total)

    