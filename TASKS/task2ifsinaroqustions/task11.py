"""
11. Ask the user to enter a year.
    Display "Leap year" if divisible by 4, otherwise 
    "Not a leap year".
"""

year = int(input("enter a year:"))

if (year%100 == 0 and year%400 ==0) or (year%100!=0 and year%4==0):
    print("leap year")
else:
    print("not leap year")
