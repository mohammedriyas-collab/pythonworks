"""
2. Even Numbers
Using list comprehension, create a list of even numbers from 1 to 20.


"""
even_number = [num for num in range(1,21) if num%2==0]

print(even_number)