# PAGE 3
a = 33
b = 200
if b > a:
    print("b is greater than a")

# PAGE 4
a = 33
b = 200
if b > a:
print("b is greater than a")  # This would cause IndentationError

a = 33
b = 200
if b > a:
    print("b is greater than a")

# PAGE 5
a = 33
b = 33
if b > a:
    print("b is greater than a")
elif a == b:
    print("a and b are equal")

# PAGE 6
a = 200
b = 33
if b > a:
    print("b is greater than a")
elif a == b:
    print("a and b are equal")
else:
    print("a is greater than b")

# PAGE 7
a = 200
b = 33
if b > a:
    print("b is greater than a")
else:
    print("b is not greater than a")

a = 200
b = 33
c = 500
if a > b and c > a:
    print("Both conditions are True")

a = 200
b = 33
c = 500
if a > b or a > c:
    print("At least one of the conditions is True")

a = 33
b = 200
if not a > b:
    print("a is NOT greater than b")

# PAGE 8
x = 41
if x > 10:
    print("Above ten,")
    if x > 20:
        print("and also above 20!")
    else:
        print("but not above 20.")

# PAGE 9
score = 85
if score >= 90:
    print("Grade: A")
elif score >= 80 and score < 90:
    print("Grade: B")
elif score >= 70:
    print("Grade: C")
else:
    print("Grade: F")

# PAGE 10
# Pseudocode
# match expression:
#     case x:
#         code block
#     case y:
#         code block
#     case z:
#         code block

# PAGE 11
day = 4
match day:
    case 1:
        print("Monday")
    case 2:
        print("Tuesday")
    case 3:
        print("Wednesday")
    case 4:
        print("Thursday")
    case 5:
        print("Friday")
    case 6:
        print("Saturday")
    case 7:
        print("Sunday")

# PAGE 12
day = 4
match day:
    case 6:
        print("Today is Saturday")
    case 7:
        print("Today is Sunday")
    case _:
        print("Looking forward to the weekend")

# PAGE 13
month = 5
day = 4
match day:
    case 1 | 2 | 3 | 4 | 5 if month == 4:
        print("A weekday in April")
    case 1 | 2 | 3 | 4 | 5 if month == 5:
        print("A weekday in May")
    case _:
        print("No match")

# PAGE 14
i = 1
while i < 6:
    print(i)
    i += 1

# PAGE 15
i = 1
while i < 6:
    print(i)
    if i == 3:
        break
    i += 1

# PAGE 16
i = 0
while i < 6:
    i += 1
    if i == 3:
        continue
    print(i)

# PAGE 17
i = 1
while i < 6:
    print(i)
    i += 1
else:
    print("i is no longer less than 6")

# PAGE 18
fruits = ["apple", "banana", "cherry"]
for x in fruits:
    print(x)

# PAGE 19
fruits = ["apple", "banana", "cherry"]
for x in fruits:
    print(x)
    if x == "banana":
        break

fruits = ["apple", "banana", "cherry"]
for x in fruits:
    if x == "banana":
        break
    print(x)
