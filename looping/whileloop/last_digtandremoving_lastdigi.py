
"""find the last digit"""


# number = int(input("enter the numebr:"))
number = 1250
 
while(number != 0):
   
   last_digit= number%10

   print(last_digit)

   number=number//10
