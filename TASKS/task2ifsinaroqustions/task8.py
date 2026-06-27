"""8. Store a correct OTP 5678.
   Ask user to enter OTP.
   Display "Verified" or "Invalid OTP"""

db_otp=5678

user_otp=int(input("enter OTP:"))

if user_otp == db_otp :
    print("verifide")
else:
    print("invalide otp ")
    
