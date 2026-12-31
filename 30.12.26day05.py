text = "hi"
number = 10

print(type(text))
print(type(number))
print(len(text))

print(text.upper())
print(number.bit_length())
age = 25
height = 1.75
name = "afia"
is_student = True
nothing = None

print(age, type(age))
print(height, type(height))
print(name, type(name), len(name))
print(is_student, type(is_student))
print(nothing, type(nothing))
password = "123a"
print(len(password))

text = """Python is easy to learn.
Python is powerful.
Many people love python."""

print(text.count("Python"))
print(text.count("python"))
print(text.count("$"))
raw_price = "$1,299.99"
clean_price = raw_price.replace("$", "").replace(",", "")
print(clean_price)
name = "Sam"
age = 34
is_student = False

print(f"My name is {name}, I am {age} years old, and student status is {is_student}.")
print(f"2 + 3 = {2 + 3}")
print(f"{{This is me}}")
