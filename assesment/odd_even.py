"""
diplay   odd and even"""


odd_count=0
even_count = 0

limit = int(input("enter the limit:"))

for i in range(1,limit+1):

    if i%2==0:

        even_count +=1
    else:

        odd_count +=1

print("even count:",even_count)

print("odd count",odd_count)