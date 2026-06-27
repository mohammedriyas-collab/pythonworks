"""
bmi 
"""

def calculate_bmi(height_in_cm,weight_in_kg):

    height_in_meter = height_in_cm/100

    bmi = weight_in_kg / height_in_meter **2

    bmi= round(bmi)

    return bmi
    



print(calculate_bmi(173,73))

