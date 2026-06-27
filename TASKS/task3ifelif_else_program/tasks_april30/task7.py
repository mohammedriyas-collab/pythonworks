"""
7. Write a program to display product of even numbers and sum of odd numbers from 10 to 20
"""

product_even = 1
sum_odd = 0
for num in range(10,21):
  if num %2 ==0:
    product_even = product_even * num

  else:
     sum_odd = sum_odd + num

print("product of eveen number",product_even)

print("sum of odd number",sum_odd)