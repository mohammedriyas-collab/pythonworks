"""
1. List Comprehension – Squares
Create a list of squares from 1 to 10 using list comprehension.
Expected Output:
[1, 4, 9, 16, 25, 36, 49, 64, 81, 100]

"""

square = [num**2 for num in range(1,11)]
print(square)