
# Day 02 - Exercises
# 30 Days of Python Challenge

# LEVEL 1

# 1. Variables
first_name = "Rahul"
last_name = "Dungdung"
full_name = first_name + " " + last_name

country = "India"
city = "Bhubaneswar"
age = 20
year = 2026

is_married = False
is_true = True
is_light_on = True

# 2. Multiple variable assignment
name, course, college = "Rahul", "Computer Engineering", "IIIT Bhubaneswar"

print("LEVEL 1")
print(first_name, last_name, full_name)
print(country, city, age, year)
print(is_married, is_true, is_light_on)
print(name, course, college)


# LEVEL 2

# 1. Check data types
print("\nData Types:")
print(type(first_name))
print(type(last_name))
print(type(full_name))
print(type(country))
print(type(city))
print(type(age))
print(type(year))
print(type(is_married))
print(type(is_true))
print(type(is_light_on))

# 2. Find length of first name
print("\nFirst Name Length:", len(first_name))

# 3. Compare first name and last name length
print("Are lengths equal?", len(first_name) == len(last_name))

# 4. Declare numbers
num_one = 5
num_two = 4

# 5-11. Mathematical operations
total = num_one + num_two
diff = num_one - num_two
product = num_one * num_two
division = num_one / num_two
remainder = num_two % num_one
exp = num_one ** num_two
floor_division = num_one // num_two

print("\nMathematical Operations:")
print("Total:", total)
print("Difference:", diff)
print("Product:", product)
print("Division:", division)
print("Remainder:", remainder)
print("Exponent:", exp)
print("Floor Division:", floor_division)

# 12. Circle calculations
import math

radius = 30
area_of_circle = math.pi * radius ** 2
circum_of_circle = 2 * math.pi * radius

print("\nCircle Calculations:")
print("Area:", area_of_circle)
print("Circumference:", circum_of_circle)

# Take radius as user input
user_radius = float(input("Enter circle radius: "))
user_area = math.pi * user_radius ** 2
print("Area using entered radius:", user_area)

# 13. Take personal information from user
print("\nEnter Your Details:")
input_first_name = input("First name: ")
input_last_name = input("Last name: ")
input_country = input("Country: ")
input_age = input("Age: ")

print("\nYour Details:")
print("First Name:", input_first_name)
print("Last Name:", input_last_name)
print("Country:", input_country)
print("Age:", input_age)

# 14. Display Python reserved keywords
import keyword

print("\nPython Keywords:")
print(keyword.kwlist)

# You can also run help("keywords") in Python shell.
