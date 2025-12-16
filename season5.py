# PAGE 3
def function_name(parameters):
    # block of code
    return result

# PAGE 4
def greet():
    print("Hello from a function")

# PAGE 5
def my_function():
    print("Hello from a function")

my_function()

# PAGE 7
temp1 = 77
celsius1 = (temp1 - 32) * 5 / 9
print(celsius1)
temp2 = 95
celsius2 = (temp2 - 32) * 5 / 9
print(celsius2)
temp3 = 50
celsius3 = (temp3 - 32) * 5 / 9
print(celsius3)

def fahrenheit_to_celsius(fahrenheit):
    return (fahrenheit - 32) * 5 / 9

print(fahrenheit_to_celsius(77))
print(fahrenheit_to_celsius(95))
print(fahrenheit_to_celsius(50))

# PAGE 8
def greet():
    print('Hello World!')

# PAGE 10
def get_greeting():
    return "Hello from a function"

message = get_greeting()
print(message)

def get_greeting():
    return "Hello from a function"

print(get_greeting())

# PAGE 11
def greet():
    print('Hello World!')

# call the function
greet()
print('Outside function')

# PAGE 12
n = 10

# use pass inside if statement
if n > 10:
    pass

print('Hello')

def future_function():
    pass

# this will execute without any action or error
future_function()

# PAGE 13
# function with two arguments
def add_numbers(num1, num2):
    sum = num1 + num2
    print("Sum: ", sum)

# function call with two values
add_numbers(5, 4)

# PAGE 14
def greet(name):
    print("Hello", name)

# pass argument
greet("John")

# PAGE 15
def my_function(name): # name is a parameter
    print("Hello", name)

my_function("Emil") # "Emil" is an argument

# PAGE 16
def my_function(fname, lname):
    print(fname + " " + lname)

my_function("Emil")

# PAGE 17
def my_function(name = "friend"):
    print("Hello", name)

my_function("Emil")
my_function("Tobias")
my_function()
my_function("Linus")

# PAGE 18
def my_function(fruits):
    for fruit in fruits:
        print(fruit)

my_fruits = ["apple", "banana", "cherry"]
my_function(my_fruits)

def my_function(person):
    print("Name:", person["name"])
    print("Age:", person["age"])

my_person = {"name": "Emil", "age": 25}
my_function(my_person)

# PAGE 19
def greet(): # local variable
    message = 'Hello'
    print('Local', message)

greet()
# try to access message variable # outside greet() function
print(message)

# PAGE 20
# declare global variable
message = 'Hello'

def greet(): # declare local variable
    print('Local', message)

greet()
print('Global', message)

# PAGE 21
def outer():
    message = 'local' # nested function
    def inner(): # declare nonlocal variable
        nonlocal message
        message = 'nonlocal'
        print("inner:", message)
    inner()
    print("outer:", message)

outer()

# PAGE 22
def myfunc():
    x = 300
    def myinnerfunc():
        print(x)
    myinnerfunc()

myfunc()

# PAGE 23
def recurse():
    ...
    recurse()
    ...

def countdown(n):
    if n <= 0:
        print("Done!")
    else:
        print(n)
        countdown(n - 1)

countdown(5)

# PAGE 24
def factorial(n): # Base case
    if n == 0 or n == 1:
        return 1 # Recursive case
    else:
        return n * factorial(n - 1)

print(factorial(5))

def fibonacci(n):
    if n <= 1:
        return n
    else:
        return fibonacci(n - 1) + fibonacci(n - 2)

print(fibonacci(7))
