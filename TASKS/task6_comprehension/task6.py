"""

6. Filter Positive Numbers
Using list comprehension, create a list containing only positive numbers.

nums = [-10, 5, -3, 8, 0, 12]


"""
nums = [-10, 5, -3, 8, 0, 12]

posi_num = [n for n in nums if n >0 ]
print(posi_num)