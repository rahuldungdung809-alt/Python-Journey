'''1. Add 3 and 4.
2. Subtract 3 from 4.
3. Multiply 3 by 4.
4. Find the remainder when 4 is divided by 3.
5. Find the result of 4 divided by 3.
6. Find \(4\) raised to the power of \(3\).'''

print(3+4)
print(4-3)
print(3*4)
print(4%3)
print(4/3)
print(4**3)

'''Write a Python program to display the following information:
1. Your first name
2. Your family name
3. Your country
4. Your statement: I am enjoying 30 days of python'''
print("Rahul")
print("Dungdung")
print("India")
print("I am enjoying 30 days of python")

'''Check the data type of each value using Python's type() function.
1. 10
2. 9.8
3. 3.14
4. 4 - 4j
5. "Rahul"
6. True
7. [1, 2, 3]
8. (1, 2, 3)
9. {"name": "Rahul"}
10. {1, 2, 3}'''
print(type(10))
print(type(9.8))
print(type(3.14))
print(type(4-4j))
print(type("Rahul"))
print(type(True))
print(type([1,2,3]))
print(type((1,2,3)))
print(type({"name": "Rahul"}))
print(type({1,2,3}))

'''ind the Euclidean distance between two points:
- Point 1: (2, 3)
- Point 2: (10, 8)'''
import math

x1, y1 = 2, 3
x2, y2 = 10, 8

distance = math.sqrt((x2-x1)**2 + (y2-y1)**2)

print(distance)

'''Find the length of the following strings using Python's len() function.
1. "Python"
2. "30DaysOfPython"
3. "I am enjoying this challenge"'''
print(len("Python"))
print(len("30DaysOfPython"))
print(len("I am enjoying this challenge"))

'''compare the length of these two strings using Python:
- "Python"
- "Dragon" '''
print(len("Python") == len("Dragon"))

'''num_one = 5
num_two = 4

# 1. Add num_one and num_two
# 2. Subtract num_two from num_one
# 3. Multiply num_one and num_two
# 4. Divide num_one by num_two
# 5. Find the remainder
# 6. Find num_one raised to num_two
# 7. Find floor division '''
num_one=5
num_two=4
print(num_one+num_two)
print(num_one-num_two)
print(num_one*num_two)
print(num_one/num_two)
print(num_one%num_two)
print(num_one**num_two)
print(num_one//num_two)
