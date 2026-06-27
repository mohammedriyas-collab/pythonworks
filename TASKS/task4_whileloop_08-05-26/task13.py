"""

13. Factorial Calculator               # 5  = 1 *2*3*4*5*=120
     Ask the user for a number and 
     calculate its factorial using a while loop.

"""

number= int(input("enter the number:"))
fact = 1

i = 1 
while( i <= number ):
    fact = fact*i
    i = i+1
print(f"{number}!={fact}")

 

     
