# Enhanced Scientific Calculator

import math

def add(x, y):
    return x + y

def subtract(x, y):
    return x - y

def multiply(x, y):
    return x * y

def divide(x, y):
    if y == 0:
        raise ValueError("Cannot divide by zero!")
    return x / y

def square_root(x):
    if x < 0:
        raise ValueError("Cannot take square root of negative number!")
    return math.sqrt(x)

def sine(x):
    return math.sin(math.radians(x))  # Convert degrees to radians

def cosine(x):
    return math.cos(math.radians(x))

def tangent(x):
    return math.tan(math.radians(x))

def log10(x):
    if x <= 0:
        raise ValueError("Logarithm undefined for non-positive numbers!")
    return math.log10(x)

def natural_log(x):
    if x <= 0:
        raise ValueError("Natural log undefined for non-positive numbers!")
    return math.log(x)

def exponential(x):
    return math.exp(x)

def power(x, y):
    return math.pow(x, y)

def calculator():
    print("Welcome to the Scientific Calculator!")
    print("Select operation:")
    print("1. Add")
    print("2. Subtract")
    print("3. Multiply")
    print("4. Divide")
    print("5. Square Root")
    print("6. Sine (degrees)")
    print("7. Cosine (degrees)")
    print("8. Tangent (degrees)")
    print("9. Log (base 10)")
    print("10. Natural Log")
    print("11. Exponential (e^x)")
    print("12. Power (x^y)")
    
    while True:
        choice = input("Enter choice (1-12) or 'q' to quit: ")
        
        if choice == 'q':
            print("Goodbye!")
            break
        
        if choice in ['1', '2', '3', '4', '12']:
            # Binary operations
            try:
                num1 = float(input("Enter first number: "))
                num2 = float(input("Enter second number: "))
                
                if choice == '1':
                    print(f"{num1} + {num2} = {add(num1, num2)}")
                elif choice == '2':
                    print(f"{num1} - {num2} = {subtract(num1, num2)}")
                elif choice == '3':
                    print(f"{num1} * {num2} = {multiply(num1, num2)}")
                elif choice == '4':
                    print(f"{num1} / {num2} = {divide(num1, num2)}")
                elif choice == '12':
                    print(f"{num1} ^ {num2} = {power(num1, num2)}")
            except ValueError as e:
                print(f"Error: {e}")
            except Exception as e:
                print(f"Unexpected error: {e}")
        elif choice in ['5', '6', '7', '8', '9', '10', '11']:
            # Unary operations
            try:
                num = float(input("Enter number: "))
                
                if choice == '5':
                    print(f"sqrt({num}) = {square_root(num)}")
                elif choice == '6':
                    print(f"sin({num}°) = {sine(num)}")
                elif choice == '7':
                    print(f"cos({num}°) = {cosine(num)}")
                elif choice == '8':
                    print(f"tan({num}°) = {tangent(num)}")
                elif choice == '9':
                    print(f"log10({num}) = {log10(num)}")
                elif choice == '10':
                    print(f"ln({num}) = {natural_log(num)}")
                elif choice == '11':
                    print(f"e^{num} = {exponential(num)}")
            except ValueError as e:
                print(f"Error: {e}")
            except Exception as e:
                print(f"Unexpected error: {e}")
        else:
            print("Invalid input. Please enter a number between 1 and 12 or 'q' to quit.")

if __name__ == "__main__":
    calculator()
