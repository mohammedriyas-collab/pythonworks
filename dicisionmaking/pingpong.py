"""
number = ?

diplay ping if number / by 3
diplay pong if number / by 5
diplay pingpong if number / by 15
invalid number otherwise
"""

number = int(input("enter number:"))

if number%15==0:
    print("pingpong")
elif number%5==0:
    print("pong")
elif number%3==0:
   print("ping")
else:
    print("invalid number")