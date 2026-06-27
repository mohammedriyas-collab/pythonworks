"""
8. Write a program to check shopping delivery:
   Order amount > 2000 → Free delivery
   1000–2000 → Rs.50 delivery
   <1000 → Rs.100 delivery

"""
order_amount = float(input("enter the amount:"))

if order_amount > 2000 :
    delivery = 0
elif order_amount >=1000 and  order_amount <=2000 :
    delivery = 50
else:
    delivery = 100 
# total_amount= order_amount + delivery
# print( f"{order_amount}+{delivery}={order_amount}")
    
print("delivery charge rs =",delivery)
print("totala amount=",order_amount + delivery)