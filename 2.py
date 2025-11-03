# تعریف متغیر و نوع داده
A = int(10)

# بررسی نوع داده با تابع type()
x = 5
# نمایش نوع داده متغیر x
print(type(x))

# تعیین نوع داده هنگام مقداردهی
x = "Hello World"
# display x:
print(x)
# display the data type of x:
print(type(x))

x = 20
# display x:
print(x)
# display the data type of x:
print(type(x))

x = ["apple", "banana", "cherry"]
# display x:
print(x)
# display the data type of x:
print(type(x))

x = frozenset({"apple", "banana", "cherry"})
# display x:
print(x)
# display the data type of x:
print(type(x))

# تنظیم نوع داده خاص
x = str("Hello World")
# display x:
print(x)
# display the data type of x:
print(type(x))

x = int(20)
# display x:
print(x)
# display the data type of x:
print(type(x))

x = list(("apple", "banana", "cherry"))
# display x:
print(x)
# display the data type of x:
print(type(x))

x = bool(5)
# display x:
print(x)
# display the data type of x:
print(type(x))

# انواع داده عددی در پایتون
x = 1  # int
y = 2.8  # float
z = 1j  # complex
print(type(x))
print(type(y))
print(type(z))

x = 1
y = 326565656525649
z = -454512154
print(type(x))
print(type(y))
print(type(z))

x = 3+5j
y = 5j
z = -5j
print(type(x))
print(type(y))
print(type(z))

x = 1.10
y = 1.0
z = -35.59
print(type(x))
print(type(y))
print(type(z))

# Casting - تبدیل نوع
# convert from int to float:
x = float(1)
# convert from float to int:
y = int(2.8)
# convert from int to complex:
z = complex(1)
print(x)
print(y)
print(z)
print(type(x))
print(type(y))
print(type(z))

# Python Casting examples
x = int(1)
y = int(2.8)
z = int("3")
print(x)
print(y)
print(z)

x = float(1)
y = float(2.8)
z = float("3")
w = float("4.2")
print(x)
print(y)
print(z)
print(w)

x = str("s1")
y = str(2)
z = str(3.0)
print(x)
print(y)
print(z)

# رشته‌ها در پایتون
# You can use double or single quotes:
print("Hello")
print('Hello')

print("It's alright")
print("He is called 'Johnny' ")
print('He is called "Johnny" ')

# اختصاص رشته به متغیر
a = "Hello"
print(a)

# رشته چندخطی با سه نقل قول
a = """Lorem ipsum dolor sit amet,
consectetur adipiscing elit,
sed do eiusmod tempor incididunt
ut labore et dolore magna aliqua."""
print(a)

a = '''Lorem ipsum dolor sit amet,
consectetur adipiscing elit,
sed do eiusmod tempor incididunt
ut labore et dolore magna aliqua.'''
print(a)

# رشته به عنوان آرایه (index)
a = "Hello, World!"
print(a[1])

# پیمایش رشته با حلقه
for x in "banana":
    print(x)

# طول رشته
a = "Hello, World!"
print(len(a))

# بررسی وجود زیررشته
txt = "The best things in life are free!"
print("free" in txt)

# برش رشته (slicing)
b = "Hello, World!"
print(b[2:5])  
print(b[:5])   
print(b[2:])   
print(b[-5:-2])  

# متدهای رشته‌ای
a = "Hello, World!"
print(a.upper())  # Upper Case

a = "Hello, World!"
print(a.lower())  # Lower Case

a = " Hello, World! "
print(a.strip())  # Remove Whitespace

a = "Hello, World!"
print(a.replace("H", "J"))  # Replace String

a = "Hello, World!"
b = a.split(",")  # Split String
print(b)

# الحاق رشته‌ها
a = "Hello"
b = "World"
c = a + b
print(c)

a = "Hello"
b = "World"
c = a + " " + b
print(c)

# قالب‌بندی رشته‌ها
age = 36
# This will produce an error:
# txt = "My name is John, I am " + age
# print(txt)

# F-string
age = 36
txt = f"My name is John, I am {age}"
print(txt)

price = 59
txt = f"The price is {price} dollars"
print(txt)

price = 59
txt = f"The price is {price:.2f} dollars"  # نمایش با دو رقم اعشار
print(txt)

txt = f"The price is {20 * 59} dollars"
print(txt)

x = 10
y = 20
result = f"The sum of {x} and {y} is {x + y}."
print(result)  # Output: The sum of 10 and 20 is 30.

name = "Alice"
age = 30
greeting = f"Hello, I'm {name} and I'm {age} years old."
print(greeting)  # Output: Hello, I'm Alice and I'm 30 years old.

# Escape Character
txt = 'It\\'s alright.
print(txt)

txt = "This will insert one \\ (backslash)."
print(txt)

txt = "Hello\\nWorld!"
print(txt)

txt = "Hello\\rWorld!"
print(txt)

txt = "Hello\\tWorld!"
print(txt)

# This example erases one character (backspace):
txt = "Hello \\bWorld!"
print(txt)

# بولین‌ها در پایتون
print(10 > 9)
print(10 == 9)
print(10 < 9)

a = 200
b = 33
if b > a:
    print("b is greater than a")
else:
    print("b is not greater than a")

# تابع isinstance برای بررسی نوع داده
x = 200
print(isinstance(x, int))

# عملگرهای حسابی
x = 5
y = 3
print(x + y)

x = 12
y = 3
print(x / y)

x = 15
y = 2
print(x // y)

x = 2
y = 5
print(x ** y)  # same as 2*2*2*2*2

x = 5
y = 3
print(x - y)

x = 5
y = 3
print(x * y)

# عملگرهای انتساب
x = 5
print(x)

x = 5
x += 3  # x = x + 3
print(x)

# عملگرهای مقایسه‌ای
x = 5
y = 3
print(x == y)
print(x != y)
print(x >= y)

# عملگرهای منطقی
x = 5
print(x > 3 and x < 10)
print(x > 3 or x < 4)
print(not (x > 3 and x < 10))

# عملگرهای هویت
x = ["apple", "banana"]
y = ["apple", "banana"]
z = x
print(x is z)  # returns True because z is the same object as x
print(x is y)  # returns False because x is not the same object as y
print(x == y)  # True because contents are equal

x = ["apple", "banana"]
y = ["apple", "banana"]
z = x
print(x is not z)  # returns False
print(x is not y)  # returns True
print(x != y)      # False (same contents)

# عملگرهای عضویت
x = ["apple", "banana"]
print("banana" in x)
print("pineapple" not in x)

# عملگرهای بیتی
print(6 & 3)  # AND
print(6 | 3)  # OR

# اولویت عملگرها
print((6 + 3) - (6 + 3))
\"\"\"
Parenthesis have the highest precedence, and need to be 
evaluated first.
The calculation above reads 9 - 9 = 0
\"\"\"
