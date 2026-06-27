"""create a function is_odd  return if number is even  else return false"""

def is_odd(num):

    if num%2 != 0:
        return True
    else:
        return False
result=is_odd(9)

print("result",result)