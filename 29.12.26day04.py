from ast import Store


a = int(input("Enter a number: "))

if a % 2 == 0:
    print("Even")
else:
    print("Odd")
    a = int(input("Enter first number: "))
b = int(input("Enter second number: "))

if a > b:
    print(a)
elif b > a:
    print(b)
else:
    print("Both are equal")
numbers = [10, 20, 30, 40, 50]

print(numbers)
print(numbers[2])
print(len(numbers))
fruits = ["Apple", "Banana", "Mango"]

fruits.append("Orange")

print(fruits)
fruits = ["Apple", "Banana", "Mango"]

fruits.insert(1, "Orange")

print(fruits)
fruits = ["Apple", "Banana", "Mango"]

fruits.remove("Banana")

print(fruits)
# This is a single-line comment

# 1. Create username
# 2. Print message to user
# 3. Process data

# Store the final exam score
x = 10
print(x)

x = 9 # final exam score
print(x)
print("Hi Python")
print('Hi Python')

print("--------------------")
print("    Learn Python    ")
print("--------------------")
print("Hi \"Python\"")
print('Hi "Python"')
print('Hi \'Python\'')

print("Path: C:\\Users\\Baraa")
print("Message 1\nMessage 2")
print("Message 1\n\n\nMessage 2")
print("Message 1\tMessage 2")

print("""Your Learning Path:
\t- Python Basics
\t- Data Engineering
\t- AI""")
price = 100
quantity = 3
subtotal = price * quantity
print("Subtotal =", subtotal)

discount = subtotal * 0.10
print("Discount =", discount)

final_total = subtotal - discount
print("Final Total:", final_total)
x = 1
print(x)
x = 2
print(x)
y = x + 3
print(y)
name = "Maria"
language = "Python"
print("My name is", name)
print(name, "is learning", language)
print(name, "wants to become", language, "expert")

name = "Baraa"
language = "JavaScript"
print("My name is", name)
print(name, "is learning", language)
print(name, "wants to become", language, "expert")

