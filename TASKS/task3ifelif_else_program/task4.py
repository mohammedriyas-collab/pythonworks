"""
4. Write a program to classify a triangle based on sides:
   All equal → Equilateral
   Two equal → Isosceles
   All different → Scalene
"""

side_1 = int(input("enter the side 1:"))

side_2 = int(input("enter the side 2:"))  

side_3 = int(input("enter the side 3:"))  

if side_1 == side_2 == side_3:
    print("equilateral")

elif side_1 == side_2 or side_2 == side_3 or side_3 == side_1:
    print("isosceles")

else:
    print("scalene")
