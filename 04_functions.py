# Functions
# A function is a block of code which only runs when it is called.
# You can pass data, known as parameters, into a function.
# A function can return data as a result.

# 1. Creating and Calling a Function
# In Python a function is defined using the def keyword.

def my_function():
    print("Hello from a function")

my_function() # Calling the function

# 2. Arguments
# Information can be passed into functions as arguments.
# Arguments are specified after the function name, inside the parentheses.

def greet(name):
    print(f"Hello, {name}!")

greet("Mirza")
greet("Ali")

# 3. Number of Arguments
# By default, a function must be called with the correct number of arguments.

def full_name(fname, lname):
    print(fname + " " + lname)

full_name("Mirza", "Baig")

# 4. Arbitrary Arguments, *args
# If you do not know how many arguments that will be passed into your function, add a * before the parameter name.
# This way the function will receive a tuple of arguments.

def my_kids(*kids):
    print("The youngest child is " + kids[2])

my_kids("Emil", "Tobias", "Linus")

# 5. Keyword Arguments
# You can also send arguments with the key = value syntax.
# This way the order of the arguments does not matter.

def my_children(child3, child2, child1):
    print("The youngest child is " + child3)

my_children(child1 = "Emil", child2 = "Tobias", child3 = "Linus")

# 6. Arbitrary Keyword Arguments, **kwargs
# If you do not know how many keyword arguments that will be passed into your function, add two asterisk: ** before the parameter name.
# This way the function will receive a dictionary of arguments.

def my_profile(**kid):
    print("His last name is " + kid["lname"])

my_profile(fname = "Tobias", lname = "Refsnes")

# 7. Default Parameter Value
# If we call the function without argument, it uses the default value.

def my_country(country = "Pakistan"):
    print("I am from " + country)

my_country("Sweden")
my_country()

# 8. Return Values
# To let a function return a value, use the return statement.

def my_multiplication(x):
    return 5 * x

print(my_multiplication(3))
print(my_multiplication(5))

# 9. Lambda Functions
# A lambda function is a small anonymous function.
# A lambda function can take any number of arguments, but can only have one expression.

# Syntax:
# lambda arguments : expression

x = lambda a : a + 10
print(x(5))

x = lambda a, b : a * b
print(x(5, 6))


# Exercise
# Create a function called 'calculate_area' that takes 'width' and 'height' as arguments.
# It should return the area of a rectangle.
# Call the function with width=5 and height=10 and print the result.

def calculate_area(width, height):
    return width * height

area = calculate_area(5, 10)
print(f"Area: {area}")

# End of Session 😉
