"""
4. Display sum of even numbers from 50 to 100
"""

total = 0
for num in range(50,101):
    if num%2==0:
        total = total + num
print(total)