

# number = 456

# number_copy = number

# large = 0
# smalest = number % 10
# while (number != 0):
#     digit = number % 10
#     if digit > large:
#         large = digit
#     number= number // 10

# print ("lagre number",large)

# while(number_copy != 0):
#     digit = number_copy % 10
#     if digit < smalest:
#         smalest = digit
#     number_copy= number_copy // 10
# print("smalest number ",smalest)






# number = int(input("enter the number:"))#123
number = 456


large = 0

smalest = number % 10

while (number != 0):

    digit = number % 10  #123=12

    if digit > large:

        large = digit
    # else:

    if digit < smalest:
        smalest = digit
     

    number= number // 10

print ("lagre number",large)
print ("small number ",smalest)

