"""
6. Write a program to display product of even numbers from 10 to 25
"""             

product = 1
for num in range(10,26):
    if num % 2 ==0: 
        product = product * num 

print(product)