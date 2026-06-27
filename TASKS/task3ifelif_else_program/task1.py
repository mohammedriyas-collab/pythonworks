"""
1. Write a program to calculate salary with bonus:
   If salary < 20000 → 20% bonus
   20000–50000 → 10% bonus
   >50000 → 5% bonus
   """
 
salary = int(input("enter the salary:"))

if salary < 20000 :
   bonus  = salary * (20 / 100)

elif salary >=20000   and  salary <= 50000 :
   bonus  = salary * (10/100)

# elif salary >50000 :
#    bonus = salary * (5/100)
   
else:
   bonus = salary * (5/100)
 

total_salary = salary + bonus
print("basic salary",salary)
print("bouns",bonus)
print(f"Total salary is  {salary} + {bonus}={total_salary}")