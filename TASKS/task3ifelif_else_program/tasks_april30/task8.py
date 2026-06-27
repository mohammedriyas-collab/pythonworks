"""
8. Factorial of a number
"""

number_user =int (input("enter the number"))

fact = 1

for num in range(1,number_user+1):

    fact = fact * num
    
print(f"factorial of {number_user}!= {fact}")# print(num,"!=",fact)  



