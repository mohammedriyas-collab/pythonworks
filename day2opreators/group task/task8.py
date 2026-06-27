"""*8. Electricity Bill Calculation
Electricity usage:

 First 100 units → ₹5/unit
 Next 100 units → ₹7/unit
 Remaining units → ₹10/unit

User consumed 250 units.

Task: Calculate total bill.
"""

unit = 250 

frist=100 * 5 
next = 100 * 7 
remaining=50 * 10

total_bill = frist + next + remaining 
print(total_bill)