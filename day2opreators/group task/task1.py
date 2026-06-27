"""
item price =750
quantity=4
dicount= 10% on total amount
delivery charge=50(only if the total after discount
is lesthan 2000)
calculate the final amount to be paid

"""
item_price=750

quan=4

deli_charge=50

total_price=item_price*quan

discount=(10/100)*total_price

final_amount=(total_price-discount)+deli_charge
print("final amount=",final_amount)







 
# if final_amount < 2000:
#      delivery_charge=50
# else:
#     delivery_charge=0

