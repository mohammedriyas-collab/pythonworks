"""
9. ATM Balance Checker
   Write functions for deposit, withdrawal, and balance checking in an ATM system.
"""

balance = 1000
def atm(deposit,withdrawal,balance):
    if deposit :
        balance = balance + deposit                     #not completed
        print("deposited",deposit)

    elif withdrawal:
        if withdrawal <= balance:
            balance-=withdrawal
            print("withdrawn:",withdrawal)
        else:
            print("insufficent balance")

    elif balance:
        print("balance = ",balance)

atm(1000,0,())


         

