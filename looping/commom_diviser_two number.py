
num1 =48

num2=18

smalest_num = num1 if num1 <num2 else num2

for i in range(1,smalest_num+1):

  if num1%i==0 and num2%i==0 :
    print(i)