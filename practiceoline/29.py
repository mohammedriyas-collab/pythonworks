num1=int(input("enter the number1:"))
num2=int(input("enter the number2:"))
opertor=input("enter the opretot(+-*/):")

match opertor:
    case "+": print(f"{num1}+{num2}={num1+num2}")
    case "-": print(f"{num1}-{num2}={num1-num2}")
    case "*": print(f"{num1}*{num2}={num1*num2}")
    case "/": print(f"{num1}/{num2}={num1/num2}")
    case _: print("invalid")