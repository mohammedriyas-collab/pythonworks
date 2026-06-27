"""

15. Electricity Bill Calculator
    Ask user for units consumed. Calculate bill until 
    user enters 0. Apply simple slab rates (you can define logic).
    """

while(True):

    unit = int((input("enter the  unit(to stop calculation is 0):")))

    if unit == 0 :
        break

    if unit  >= 1 and unit <= 100:

       bill= unit * 5
    elif unit >= 101 and unit <= 200:
        bill = unit *7

    else:

        bill= unit *10

    print(bill)