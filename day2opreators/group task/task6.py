"""6. Grocery Store Billing
A customer buys:

 Rice: 5 kg at ₹60/kg
 Sugar: 2 kg at ₹45/kg
 Oil: 1.5 liters at ₹150/liter

A discount of ₹100 is applied if the total exceeds ₹500.

Task: Calculate the final bill."""


rice =  60 * 5
sugar = 45 * 2 
oil =  150 * 1.5

total_exeeds=500
discount=100

total_amount= rice + sugar + oil

if total_amount > total_exeeds:
       
        final=total_amount-discount

        print("final amount",final)


