# PAGE 3
car1 = "Ford"
car2 = "Volvo"
car3 = "BMW"

# PAGE 4
cars = ["Ford", "Volvo", "BMW"]
x = cars[0]
print(x)

import array
# ایجاد آرایه از نوع عدد صحیح
arr = array.array('i', [1, 2, 3, 4])
arr.append(5)
arr[1] = 10
print(arr)

# PAGE 6
# لیست
lst = [1, 2, 3]
lst.append(4)
print("LIST=",lst) # [1, 2, 3, 4]

# آرایه
import array
arr = array.array('i', [1, 2, 3])
arr.append(4)
print(arr) # array('i', [1, 2, 3, 4])

import array
# ایجاد آرایه از نوع عدد صحیح
arr = array.array('i', [1, 2, 3, 4])
arr.append(5)
arr[1] = 10
print(arr)

# PAGE 7
print("Enter your name:")
name = input()
print(f"Hello {name}")

# PAGE 8
name = input("Enter your name:")
print(f"Hello {name}")
fav1 = input("What is your favorite animal:")
fav2 = input("What is your favorite color:")
fav3 = input("What is your favorite number:")
print(f"Do you want a {fav2} {fav1} with {fav3} legs?")

# PAGE 9
x = input("Enter a number:")
#find the square root of the number:
y = math.sqrt(float(x))
print(f"The square root of {x} is {y}")

# PAGE 10
y = True
while y == True:
    x = input("Enter a number:")
    try:
        x = float(x);
        y = False
    except:
        print("Wrong input, please try again.")
print("Thank you!")

# PAGE 12
try:
    print(x)
except:
    print("An exception occurred")

# PAGE 13
try:
    print(x)
except NameError:
    print("Variable x is not defined")
except:
    print("Something else went wrong")

# PAGE 14
try:
    print("Hello")
except:
    print("Something went wrong")
else:
    print("Nothing went wrong")

# PAGE 15
try:
    print(x)
except:
    print("Something went wrong")
finally:
    print("The 'try except' is finished")

# PAGE 16
x = min(5, 10, 25)
y = max(5, 10, 25)
print(x)
print(y)

x = abs(-7.25)
print(x)

x = pow(4, 3)
print(x)

# PAGE 17
import math
x = math.sqrt(64)
print(x)

import math
x = math.ceil(1.4)
y = math.floor(1.4)
print(x) # returns 2
print(y) # returns 1
