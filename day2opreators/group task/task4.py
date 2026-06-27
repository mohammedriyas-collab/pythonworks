"""*4. Classroom Attendance Percentage
A student attended 42 classes out of 50 total classes.

Task:

 Calculate attendance percentage
 Check if the student is eligible (minimum required = 75%)
"""


attend_class = 42
totala_class= 50
minimum_required = 75


attendence_percentage=(attend_class / totala_class)*100

print("attendece percentege:",attendence_percentage,"%")

if attendence_percentage >= minimum_required:
    print("the student is eligible.")
else:
    print("the student is not eligible.")