def multiplication(a, b):
    return a * b    

def addition(a, b):
    return a + b

def subtraction(a, b):
    return a - b

def division(a, b):
    if b == 0:
        raise ValueError("Cannot divide by zero")
    return a / b

def main():
    print("Welcome to the simple calculator!")
    print("Please select an operation:")
    print("1. Addition")
    print("2. Subtraction")
    print("3. Multiplication")
    print("4. Division")

    choice = input("Enter your choice (1/2/3/4): ")

    if choice in ['1', '2', '3', '4']:
        num1 = float(input("Enter the first number: "))
        num2 = float(input("Enter the second number: "))

        if choice == '1':
            result = addition(num1, num2)
            print(f"The result of {num1} + {num2} is: {result}")
        elif choice == '2':
            result = subtraction(num1, num2)
            print(f"The result of {num1} - {num2} is: {result}")
        elif choice == '3':
            result = multiplication(num1, num2)
            print(f"The result of {num1} * {num2} is: {result}")
        elif choice == '4':
            try:
                result = division(num1, num2)
                print(f"The result of {num1} / {num2} is: {result}")
            except ValueError as e:
                print(e)
    else:
        print("Invalid input. Please select a valid operation.")      