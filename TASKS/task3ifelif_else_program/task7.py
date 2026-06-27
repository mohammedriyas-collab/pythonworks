"""
7. Write a program to check BMI category:
   <18.5 → Underweight
   18.5–24.9 → Normal
   25–29.9 → Overweight
   ≥30 → Obese

"""

height_in_cm = int(input("emter the height in cm:"))
weight_in_kg =  int(input("enter the weight in kg:"))

height_in_meter = height_in_cm/100  

bmi = weight_in_kg/(height_in_meter **2)

print(bmi)


if bmi < 18.5 :
    print("undrweight")
elif bmi >=18.5 and bmi  <=24.9 :
    print("normal")
elif bmi >=25 and bmi <=29.9:
    print("over weight")
else:
   print ("obese")