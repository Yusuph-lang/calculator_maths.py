'''
     CALCULATOR IN PYTHON
# 1. ADDITION
# 2. SUBTRACTION
# 3. MULTIPLICATION
# 4. DIVISION
'''
print("select an operation to perform:")
print("1. ADDITION")
print("2. SUBTRACTION")
print("3. MULTIPLICATION")
print("4. DIVISION")
num1 = float(input(" Enter the first number: "))
num2 = float(input(" Enter the second number: "))
operation = input("Enter the operation (+, -, *, /): ")
if operation == "+":
    result = num1 + num2
    print(f"The result of {num1} + {num2} is: {result}")
if operation == "-":
    result = num1 - num2
    print(f"The result of {num1} - {num2} is: {result}")
if operation == "*":
    result = num1 * num2
    print(f"The result of {num1} * {num2} is: {result}")
if operation == "/":
    if num2 != 0:
        result = num1 / num2
        print(f"The result of {num1} / {num2} is: {result}")
    else:
        print("Error: Division by zero is not allowed.")            
if operation not in ["+", "-", "*", "/"]:
    print("Invalid operation. Please select a valid operation.")            
if __name__ == "__main__":
    print("Calculator is ready to use!")

