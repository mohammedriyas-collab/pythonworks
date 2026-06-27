#21

number = int(input("enter the number:"))

count = 0
number_copy=number

while(number !=0 ):

    
    count = count+1
    number = number//10
total = 0
while(number_copy != 0 ):

    digit  = number_copy% 10
    expo= digit**count
    total=total+expo
    number_copy=number_copy//10
print(total)