"""
7. Multiplication Table Function
   Write a function that prints the 
   multiplication table of a given number.
 """


def multiplication(num):

    for i in range(1,11):
       print(f"{num}*{i}={num*i}")

multiplication(5)