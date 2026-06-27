"""4. Multiplication Table
   Ask the user for a number and print its 
   multiplication table up to 10 using a while loop.
   """
number =int(input("enter the number :"))


while(True):
    
   for i in range(1,11):
      print(f"{number}*{i}={number*i}")
   break


    