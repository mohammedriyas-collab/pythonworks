

"""
number=123      3**2 + 2**2 +1**2 ==9+4+1=14
digit_squre_sum

"""

number = 234


total = 0

while(number != 0):
    digit = number % 10
    square =  digit**2
    total= total + square
    number = number // 10
print(total)