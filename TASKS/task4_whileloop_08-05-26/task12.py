"""

12. Login System with Attempt Limit
    User gets only 3 attempts to enter correct 
    username and password. If failed, display "Account Locked".

"""
db_user_name = "mohammed"
db_password = 1234


attemt_count = 0

while(True):
    if attemt_count == 3:
        print("account locked")
        break
    attemt_count=attemt_count+1
    
    username = input("enter the user name:")
    password = int(input("enter the pass number:"))

    if username == db_user_name and password == db_password:
        print("access granted")
        break
    else:
        print("access denide")
        
