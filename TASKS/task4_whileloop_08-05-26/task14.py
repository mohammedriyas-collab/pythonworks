"""
                              0,1,1,2,3,5,8,13....
14. Fibonacci Series
    Print Fibonacci series up to n terms using a while loop.

"""

n_term = int(input("enter the number:"))

a = 0
b = 1 

i = 0

while(i < n_term):                                                                   # not clarifide   , copy from chat gpt

    print(a) #0,1,1,2,3,5,8
    c=a+b
    a=b
    b=c

    i=i+1





    