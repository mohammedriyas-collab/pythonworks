"""
diplay product of odd number from 10 to 20
"""
product = 1
for num in range(10,21):

    if num%2 !=0 :

       product= product * num    # product *= num
print(product)


