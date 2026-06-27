"""
creat a dictionry product wit id title price catoary
display price
display category"""


product = {"id":1001,"title":"iphone15","price":75000,"category":"mobile"}


print(product["price"])

print(product["category"])


# dictionar with for loop

for  k in product:
    # print(k)

    print(k,"=>",product[k])

#to update a value 

product["price"]=80000          #<===|
print(product)                  #  this are same which is adding and update are in same method   
                             
#to add a keyand value          #<===|

product["brand"]="apple"
print(product)

