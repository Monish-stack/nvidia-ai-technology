age = 19

if age >= 18:
    print("Eligible")

if age >= 18:
    print("Adult")
else:
    print("Minor")

mark = 85

if mark >= 90:
    print("Grade A")
elif mark >= 75:
    print("Grade B")
elif mark >= 50:
    print("Grade C")
else:
    print("Fail")


num = 10

if num > 0:
    if num % 2 == 0:
        print("Positive Even")
    else:
        print("Positive Odd")


a = 10
b = 20

if a > 5 and b > 10:
    print("Both conditions are true")

if a > 5 or b < 10:
    print("At least one condition is true")

if not a < 5:
    print("Condition reversed")

x = 10

result = "Even" if x % 2 == 0 else "Odd"

print(result)

day = 2

match day:
    case 1:
        print("Monday")
    case 2:
        print("Tuesday")
    case 3:
        print("Wednesday")
    case _:
        print("Invalid day")
