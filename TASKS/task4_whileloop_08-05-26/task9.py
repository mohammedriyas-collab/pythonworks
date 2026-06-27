"""9. Student Marks Entry
   Keep asking marks for students. Stop when user enters -1.
     Display total students and average marks.
"""

count = 0
total = 0



while(True):
   mark = int(input("enter the mark:"))
    
   if mark == - 1:
        avg = total/count
        break
   total = total+mark
   count = count+1

print("total students:",count)
print("average mark:",avg)




    
    
   

        
 