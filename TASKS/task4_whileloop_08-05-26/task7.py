"""7. Number Reversal
   Take a number from the user and reverse it using a while loop.

"""

number = int(input("enter the number:"))
revers=0

while(number!= 0 ):
    
    digit = number %10
    revers=revers * 10+digit
    number = number//10
   
print(revers)
  