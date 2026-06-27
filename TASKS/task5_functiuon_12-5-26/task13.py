"""13. Factorial Using Function                        #5=1*2*3*4*5*=120!
    Write a function to calculate factorial of a number.
    """
def factorial(num):
    fact=1

    for i in range(1,num+1):
        fact= fact*i
    print(f"{num}={fact}!")

factorial(5)
