"""9. Ask the user to enter bill amount.
   If amount is 1000 or more, display "Discount applied",
   else "No discount".
"""
user_bill = int(input("enter bill amount:"))

if user_bill >=1000 :
    print("discout applied")
    
else :
    print("no discount")