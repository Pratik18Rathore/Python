# Calculator

operator = input("Enter an operator (+ - * /): ")
num1 = float(input("Enter 1st num: "))
num2 = float(input("Enter 2nd num: "))

if operator == "+":
    result = num1 + num2
    print(result)
elif operator == "-":
    result = num1 - num2
    print(result)
elif operator == "*":
    result = num1 * num2
    print(result)
elif operator == "/":
    result = num1 / num2
    print(result)  
else:
    print(f"{operator} is Invalid")      