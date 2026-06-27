"""5. Even Numbers
   Print all even numbers from 1 up to a user-given number.
"""
    
number = int(input("enter the number:"))
i=0
while(i < number):
   i=i+1
   if i%2==0:
    print(i)