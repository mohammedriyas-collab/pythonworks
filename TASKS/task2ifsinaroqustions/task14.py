"""
14. Ask the user to enter a number.
    Display "Multiple of 5" if divisible by 5, otherwise 
    "Not a multiple of 5".
"""

user_number =int(input("enter a number:"))

if user_number%5==0:
    print("multiple of 5")
else:
    print("not a multiple of 5")
