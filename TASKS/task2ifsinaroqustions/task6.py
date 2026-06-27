"""6. Store a correct username "admin".
   Ask user to enter username and check if it matches.
   Display "Welcome" or "Invalid user".
"""
db_name ="admin"

user_name= input("enter user name:")
if user_name == db_name :
   print("welcome")
else:
   print("invalid user")

