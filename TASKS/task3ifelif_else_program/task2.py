"""
2. Write a program to check login:
   If username and password match → "Login Successful"
   If username correct but password wrong → "Incorrect Password"
   Else → "User not found"
   """


db_usernam = "riyaskk"

db_password = 1234



user_name = input("enter the user name:")

password = int(input("enter the password :"))

if user_name == db_usernam and password == db_password:
    print("login successful")

elif user_name == db_usernam and password != db_password:
    print("incorrect password")

else :
    print("user not found")    