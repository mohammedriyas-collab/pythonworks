"""4. Ask the user to enter a password.
   Display "Valid password" if its length is at
     least 8 characters,
     otherwise "Too short".

"""
user_pass = input("enter password:")

if len(user_pass) >= 8:
    print("valid password")
else :
    print("too short")
    