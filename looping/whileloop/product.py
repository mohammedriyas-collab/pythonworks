

number = int(input("enter the number:"))

total = 1

while (number !=0):

    digit = number % 10

    total=total * digit

    number = number // 10
    
print(total)