a = 10
print(a)

a = 20
print(a)
a = 10
b = 10.5
c = "Hello"

print(type(a))
print(type(b))
print(type(c))
a = 10
b = 3

print(a // b)
print(a % b)
print(a ** b)
a = 10.5
b = "20"

print(int(a))
print(int(b))
a = 10
b = 20

print(float(a))
print(float(b))
a = 10
b = 20

print(str(a) + str(b))
a = float(input("Enter first number: "))
b = float(input("Enter second number: "))

print(a + b)
print(a - b)
print(a * b)
print(a / b)
a = "15"
b = "5"

print(int(a) + int(b))
a = True
b = False

print(a)
print(b)
print(type(a))
a = 10
b = 5

print(a == b)
print(a != b)
print(a > b)
print(a < b)
print(a >= b)
print(a <= b)
a = 10
b = 5

print(a > 5 and b < 10)
a = 10
b = 5

print(a > 5 or b > 10)
mark = int(input("Enter your mark: "))

if mark >= 80:
    print("A")
elif mark >= 70:
    print("B")
elif mark >= 60:
    print("C")
elif mark >= 50:
    print("D")
else:
    print("Fail")