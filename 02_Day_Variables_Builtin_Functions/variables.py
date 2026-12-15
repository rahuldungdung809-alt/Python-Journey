
# Day 02 - Variables
# 30 Days of Python Challenge

# 1. Creating variables
first_name = "Rahul"
last_name = "Dungdung"
country = "India"
age = 20
college = "IIIT Bhubaneswar"

print("First Name:", first_name)
print("Last Name:", last_name)
print("Country:", country)
print("Age:", age)
print("College:", college)


# 2. Updating variable values
x = 10
y = 20

x = 30

print("\nUpdated Variables:")
print("x =", x)
print("y =", y)


# 3. Multiple variable assignment
name, marks, city = "Rahul", 85, "Bhubaneswar"

print("\nMultiple Variable Assignment:")
print(name)
print(marks)
print(city)


# 4. Assigning the same value to multiple variables
a = b = c = 100

print("\nSame Value Assignment:")
print(a, b, c)


# 5. Swapping two variables
num1, num2 = 5, 10

num1, num2 = num2, num1

print("\nAfter Swapping:")
print("num1 =", num1)
print("num2 =", num2)


# 6. Checking variable data types
print("\nVariable Data Types:")

print(type(first_name))
print(type(age))
print(type(5.8))
print(type(True))


# 7. Case-sensitive variables
name = "Rahul"
Name = "Amit"

print("\nCase-Sensitive Variables:")
print(name)
print(Name)
