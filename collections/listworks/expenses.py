
"""list    """


expenses = [11000,12000,10000,13000,14000,15000]

# display all expenses >13500

print("amount > 13.5k")
for amount in expenses:
    if amount > 13500:
        print(amount)


print("amount < 14k ")

for amount in expenses:              #for i in range(0,6):
      if amount < 14000:
           print(amount)            #if i < 14000:
                                    #print(expenses[i])
                                    
print("display all expenses bw 12 to 15 k")

for amount in expenses:
     if amount >= 12000 and amount <= 15000:
          print(amount)




