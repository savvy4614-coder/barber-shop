# get the two numbers from the user
num1 = input("Enter the first number: ")
num2 = input("Enter the second number: ")
# convert the text inputs to numbers )
num1 = float(num1)
num2 = float(num2)
# ask what operation the user wants to perform
operation = input("give operation you want to perform (+, -, *, /): ")
# 
# The logic
if operation == "+":
    result = num1 + num2
    print(f"The result of {num1} + {num2} is: {result}")
elif operation == "-":
    result = num1 - num2
    print(f"The result of {num1} - {num2} is: {result}")
elif operation == "*":
    result = num1 * num2
    print(f"The result of {num1} * {num2} is: {result}")
elif operation == "/":
    if num2 != 0:
        result = num1 / num2
        print(f"The result of {num1} / {num2} is: {result}")
    else:
        print("Error: Division by zero is not allowed.")