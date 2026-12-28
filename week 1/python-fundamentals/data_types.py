
a = 10
print(a, type(a))


b = 10.5
print(b, type(b))


c = "Python"
print(c, type(c))


d = True
print(d, type(d))


e = [10, 20, 30]
print(e, type(e))

f = (10, 20, 30)
print(f, type(f))


g = {10, 20, 30}
print(g, type(g))


h = {"name": "Monish", "age": 19}
print(h, type(h))


x = "100"
print(int(x))

y = 10
print(float(y))

z = 10.5
print(int(z))


value = input("Enter a value: ")

try:
    value = int(value)
    print("Integer")
except ValueError:
    try:
        value = float(value)
        print("Float")
    except ValueError:
        print("String")
