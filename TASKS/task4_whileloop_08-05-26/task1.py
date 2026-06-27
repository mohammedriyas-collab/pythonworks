"""1. Password Retry System
   Ask the user to enter a password. Keep asking
     until they enter the correct password "python123".
"""

db_password = "python123"

user_pass=input("enter the password:")

while(True):
    if db_password != user_pass:
     print("try again")
     user_pass=input("enter the password:")
    else:
       print("access gratend")
       break

   

          
    
  