# Modules and Packages
# A module is a file containing a set of functions you want to include in your application.
# A library is a collection of modules.

# 1. Built-in Modules
# There are several built-in modules in Python, which you can import whenever you like.

import platform

x = platform.system()
print(x)

# 2. The Math Module
# Python has a built-in module that you can use for mathematical tasks.

import math

x = math.pi
print(x)

y = math.sqrt(64)
print(y) # 8.0

z = math.ceil(1.4)
print(z) # 2

w = math.floor(1.4)
print(w) # 1

# 3. The Random Module
# Python has a built-in module that you can use to make random numbers.

import random

print(random.randrange(1, 10)) # Random number between 1 and 9

# 4. The Datetime Module
# A date in Python is not a data type of its own, but we can import a module named datetime to work with dates as date objects.

import datetime

x = datetime.datetime.now()
print(x)
print(x.year)
print(x.strftime("%A")) # Day name

# 5. Aliasing
# You can create an alias when you import a module, by using the as keyword.

import math as m

print(m.pi)

# 6. From Import
# You can choose to import only parts from a module, by using the from keyword.

from math import sqrt

print(sqrt(16)) # 4.0

# 7. Dir() Function
# There is a built-in function to list all the function names (or variable names) in a module.

import math

x = dir(math)
print(x)


# Exercise
# Import the 'random' module.
# Generate a random integer between 1 and 100.
# Print the square root of that number using the 'math' module.

import random
import math

random_num = random.randint(1, 100)
print(f"Random Number: {random_num}")
print(f"Square Root: {math.sqrt(random_num)}")

# End of Session 😉
