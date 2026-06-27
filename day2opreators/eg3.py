
"""
item_price=950
quantity=5
discount=8% on toatal price
delivery_carge=47
find final amount
"""

item_price=950
quantity=5
discount =8
delivery_charge=47

total_price=item_price*quantity
discount_amount=(8/100)*total_price

finalprice=(total_price-discount_amount)+delivery_charge


print("final amount:",finalprice)



