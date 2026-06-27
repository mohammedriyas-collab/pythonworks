calories = [ 1200,1500,1700,1800,1900,2000]
#display all consumed calories
#display calories > 1500
#display calories < 1600
# display calories in range(1500,2000)
# display total calorie
# diaplay avg calorie
# list methods


for cal in calories:
    print (cal)
for cal in calories:
    if cal >1500:
        print(cal)

for cal in calories:
    if cal <1600:
        print(cal)
    
print("====")
for cal in calories:
    if cal in range(1500,2001):
        print(cal)

total=0
for cal in calories:
    total=total+cal
    
print("total calories:",total)


entires = len(calories)

avg = total/entires

print("avg:",avg)
