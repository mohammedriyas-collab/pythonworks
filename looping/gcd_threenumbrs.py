



num1=int(input("enter the number1="))

num2=int(input("enter the number2="))

num3=int(input("enter the number3="))


smallest_number= min(num1,num2,num3)

gcd = 1

for i in range(1,smallest_number):

    if num1%i==0 and num2%i==0 and num3%i==0:

        gcd = i

print(gcd)

 