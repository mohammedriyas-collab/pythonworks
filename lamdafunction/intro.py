"""
   lambda funtion :- anyonimous funtion with single expresion          funtion = >lamda

   sytax(experetion)= lamda parameter : retun value  
   """
#function
#>
# def add(num1,num2):
#     return num1+num2      same as down
# print(add(100,200))

add=lambda num1,num2:num1+num2
print(add(100,200))                                  # =>funtion to lamda funtion  


#>
# def cube(n):
#     return n**3
# print(cube(2))

cube = lambda n:n**3
print(cube(3))

add = lambda num1,num2:num1+num2
print(add(100,200))

sub = lambda num1,num2:num1-num2
print(sub(100,80))

odd_or_even = lambda num : "even" if num%2==0 else "odd"
print(odd_or_even(10))

# write a lambda function to square the number

squre = lambda n:n**2
print(squre(6))

#write a lambda function to return largest of two number 

largesst_num = lambda num1,num2 : num1 if num1 > num2 else num2 
print(largesst_num(45,18))

#min two of number 

min_num = lambda num1, num2 : num1 if num1 <num2 else num2
print(min_num(45,18))

odd_or_even = lambda num : "even" if num%2==0 else "odd"
print(odd_or_even(5))


