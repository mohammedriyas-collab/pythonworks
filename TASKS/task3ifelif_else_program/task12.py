"""12. Write a program to check number range:
    1–50 → "Low"
    51–100 → "Medium"
    >100 → "High"
    Otherwise → "Invalid input"
"""

number = int(input("enter a number:"))

if number  >=1 and number <=50 :
    print("low")

elif number >50 and number <=100 :
    print ("medium")
elif number > 100:
    print("high")
else:
    print ("invalid input")