
"""factorial
5
eg number = 5

1*2*3*4*5= 
"""
number =int(input("enter number:"))
fact = 1

for num in range(1,number+1):

   fact= fact *num
print(f"factorial of {number}! = {fact}")    # ->print("factrial of ",number,"! =",fact)
