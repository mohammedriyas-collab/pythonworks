"""
3. Write a program to calculate discount:
   Purchase amount:
   <1000 → 5%
   1000–5000 → 10%
   >5000 → 15%
   """

purchase_amount = int(input("enter the purchased amount:"))

if purchase_amount < 1000:

    discount = purchase_amount * (5/100)

elif purchase_amount >= 1000  and purchase_amount <= 5000:

    discount = purchase_amount * (10/100)

else:
    # purchase_amount > 5000 
    discount = purchase_amount * (15/100)


total_amount = purchase_amount - discount

print("purchased amount=",purchase_amount)
print("dicount=", discount)

print(f"Total purchase amount is {purchase_amount } - {discount} = {total_amount}")

   