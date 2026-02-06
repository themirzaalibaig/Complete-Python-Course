# This is a comment
# What is Python?
# Python is a high-level, interpreted, and interactive programming language.
# It is used for a wide range of applications, including web development, data analysis, and machine learning.

# How to print "Hello World!" in Python?
# You can use the print() function to print any text or variable in Python.
# The print() function takes a string as an argument and prints it to the console.

print("Hello World!")

# Variables & it's types
# Variables are used to store data in Python.
# Each variable has a name and a value.
# The name of the variable is used to refer to the value stored in it.

name = "Mirza Ali Baig"
age = 20
# How to print the value of a variable?
# You can use the print() function to print the value of a variable.
# The print() function takes a variable as an argument and prints its value to the console.

print(name)
print(age)

name = "Imran Khan"
age = 77

print(name)
print(age)



# Constants
# Constants are variables whose values do not change throughout the program.
# In Python, constants are typically defined using uppercase letters.
# In reality, Python doesn't stop you from changing the value of a constant.
# However, it is a good practice to treat constants as read-only variables.

PI = 3.14159

print(PI)

PI = 3.14159265359 # Python won't stop you 😅

print(PI)


# Datatypes
# What is a datatype?
# A datatype is a classification that specifies which type of value a variable can hold.
# In Python, there are several built-in datatypes, including:
# int: used for whole numbers
# float: used for decimal numbers
# str: used for strings of text
# bool: used for boolean values (True or False)
# list: used for ordered collections of items
# tuple: used for ordered, immutable collections of items
# dict: used for unordered collections of key-value pairs

# How to check the datatype of a variable?
# You can use the type() function to check the datatype of a variable.
# The type() function takes a variable as an argument and returns its datatype.

print(type(name))
print(type(age))
print(type(PI))

# Exicise
# Create two variables:
# name: a string that stores your name
# age: an integer that stores your age
# then print like that "My name is Mirza Ali Baig and I am 20 years old."

name = "Mirza Ali Baig"
age = 20

print(f"My name is {name} and I am {age} years old.")


# Operators

# 1. Arthimetic Operators
# Arthimetic operators are used to perform mathematical operations on numbers.
# In Python, there are several arthimetic operators, including:
# +: addition
# -: subtraction
# *: multiplication
# /: division (returns the quotient of a division)
# //: floor division (returns the quotient of a division, rounded down to the nearest integer)
# %: modulus (returns the remainder of a division)
# **: exponentiation (raises a number to a power)

# Example
a = 10
b = 3

print(a + b) # addition
print(a - b) # subtraction
print(a * b) # multiplication
print(a / b) # division
print(a // b) # floor division
print(a % b) # modulus
print(a ** b) # exponentiation/power

# 2. Comparison Operators
# Comparison operators are used to compare two values and return a boolean value (True or False).
# In Python, there are several comparison operators, including:
# ==: equal to
# !=: not equal to
# >: greater than
# <: less than
# >=: greater than or equal to
# <=: less than or equal to

# Example
a = 10
b = 3

print(a == b) # equal to
print(a != b) # not equal to
print(a > b) # greater than
print(a < b) # less than
print(a >= b) # greater than or equal to
print(a <= b) # less than or equal to

# 3. Logical Operators
# Logical operators are used to combine multiple boolean expressions and return a boolean value (True or False).
# In Python, there are three logical operators:
# and: returns True if both expressions are True
# or: returns True if at least one expression is True
# not: returns True if the expression is False

# Example
a = True
b = False

print(a and b) # and
print(a or b) # or
print(not a) # not

# 4. Assignment Operators
# Assignment operators are used to assign values to variables.
# In Python, there are several assignment operators, including:
# =: simple assignment
# +=: addition assignment
# -=: subtraction assignment
# *=: multiplication assignment
# /=: division assignment
# //=: floor division assignment
# %=: modulus assignment
# **=: exponentiation assignment

# Example
a = 10
b = 3

a += b # addition assignment
print(a) # 13

a -= b # subtraction assignment
print(a) # 10

a *= b # multiplication assignment
print(a) # 30

a /= b # division assignment
print(a) # 10.0

a //= b # floor division assignment
print(a) # 3.0

a %= b # modulus assignment
print(a) # 0.0

a **= b # exponentiation assignment
print(a) # 0.0

# 5. Membership Operators
# Membership operators are used to test whether a value is a member of a sequence (e.g., a string, a list, or a tuple).
# In Python, there are two membership operators:
# in: returns True if the value is a member of the sequence
# not in: returns True if the value is not a member of the sequence

# Example
a = "Hello, World!"
b = "World"

print(b in a) # in
print(b not in a) # not in
print('a' in 'apple')

# 6. Identity Operators
# Identity operators are used to test whether two variables refer to the same object in memory.
# In Python, there are two identity operators:
# is: returns True if both variables refer to the same object
# is not: returns True if the variables refer to different objects

# Example
a = 10
b = 20

print(a is b) # is
print(a is not b) # is not

# End of Session 😉