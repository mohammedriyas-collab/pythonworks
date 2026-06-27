"""
an employee:
basic salary=25,000
hra=20%
bouns=5000
tax=10% on toatal salary(basic+hra+bouns)
find the final in_hand salary
"""
basic_salary=25000
hra=(20/100)*basic_salary
bonus=5000
salary=basic_salary+hra+bonus
tax=(10/100)*salary
last_salary=salary-tax
print("final salry:",last_salary)
      