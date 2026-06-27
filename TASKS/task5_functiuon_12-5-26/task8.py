"""8. Student Grade Calculator
   Create a function that accepts marks and 
   returns grade based on conditions.
"""

def grade(mark):
    if mark >= 90:
        return "A+"
    elif mark >= 80:
        return "A"
    elif mark >= 70:
        return "B"
    elif mark >=60:
        return "C"
    elif mark >= 50:
        return "D"
    else :
        return "fail"
    
print(grade(80))