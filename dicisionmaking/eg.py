




height_in_cm = int(input("enter the height in cm:"))
weight_in_kg = int(input("enter the weight in kg:"))

height_in_meter= height_in_cm/100
 
bmi =weight_in_kg/(height_in_meter**2) 

bmi = round(bmi)

print(bmi)

if bmi <19:
    print("under weight")
elif bmi in range(19,25):
    print("normal weight")
elif bmi in range(25,30):
    print("over weight")
else:
    print("obese")