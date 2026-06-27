""" 
   Create a function to calculate simple interest 
   using principal, rate, and time.

"""

def interest(principal,rate,time):
    si=(principal * rate * time)/100
    return si

print(interest(1000,5,2))