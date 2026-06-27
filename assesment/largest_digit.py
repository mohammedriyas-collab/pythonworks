"""
display largest digit in a number 

"""

number = 173

large_number = 0

while (number != 0 ):#173
      
      digit= number % 10

      if  digit > large_number:
         
         large_number = digit
            
      number= number // 10
         
print(large_number)
            