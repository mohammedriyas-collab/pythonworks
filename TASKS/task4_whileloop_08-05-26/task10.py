"""
10. Shopping Cart Total
    User enters item prices continuously.
      Stop when user types "done".
        Calculate total bill.

"""
total = 0

while(True):
    price =input("enter the price(enter done  to finish):")

    if price == "done":
        break
    total = total+int(price)

print("total bill :",total)