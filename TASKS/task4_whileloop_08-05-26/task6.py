"""6. Odd Numbers Counter
   Ask the user for a number and count how many odd numbers exist from 1 to that number.
"""

number = int(input("enter the number:"))
count=0
i=1
while(i <=  number):
   
   if i%2!=0:
      count+=1
   i+=1
print("odd number count:",count)
 

 

  
      


        