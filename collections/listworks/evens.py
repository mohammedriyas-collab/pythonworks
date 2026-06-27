

number = [ 10,11,12,7,8,9,12,13]

evens =[]
odd= []
for num in number:
    if num%2==0:
        evens.append(num)
   
print(evens)

for num in number:
    if num%2!=0:
        odd.append(num)

print(odd)

