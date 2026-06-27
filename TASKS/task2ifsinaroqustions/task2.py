"""2. Ask the user to enter their age.
   Display "Eligible to vote" if age is 18 or above, 
   otherwise "Not eligible".
"""

user_age = int(input("enter your age:"))

if user_age >=18 :
    print("eligible for vote")
else: 
    print("not eligible for vote")
    