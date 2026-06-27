"""7. Store a correct PIN 1234.
   Ask the user to enter PIN.
   Display "Access granted" or "Wrong PIN".
"""
db_pass = 1234
 
user_pass=int(input("enter the password:"))

if db_pass ==user_pass :
 print("access granted")

else:
 print("wrong pin")
