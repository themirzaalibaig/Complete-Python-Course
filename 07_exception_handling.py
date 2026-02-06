# Exception Handling
# When an error occurs, or exception as we call it, Python will normally stop and generate an error message.
# These exceptions can be handled using the try statement.

# 1. Try Except
# The try block lets you test a block of code for errors.
# The except block lets you handle the error.

try:
    print(x)
except:
    print("An exception occurred")

# 2. Many Exceptions
# You can define as many exception blocks as you want, e.g. if you want to execute a special block of code for a special kind of error.

try:
    print(x)
except NameError:
    print("Variable x is not defined")
except:
    print("Something else went wrong")

# 3. Else
# You can use the else keyword to define a block of code to be executed if no errors were raised.

try:
    print("Hello")
except:
    print("Something went wrong")
else:
    print("Nothing went wrong")

# 4. Finally
# The finally block, if specified, will be executed regardless if the try block raises an error or not.

try:
    print(x)
except:
    print("Something went wrong")
finally:
    print("The 'try except' is finished")

# 5. Raise an Exception
# As a Python developer you can choose to throw an exception if a condition occurs.
# To throw (or raise) an exception, use the raise keyword.

x = -1

if x < 0:
    # raise Exception("Sorry, no numbers below zero") # Uncomment to test
    print("Exception raised (simulated)")


# Exercise
# Create a function that divides two numbers.
# Handle the ZeroDivisionError if the user tries to divide by zero.
# Print a user-friendly message in that case.

def divide(a, b):
    try:
        result = a / b
        print(f"Result: {result}")
    except ZeroDivisionError:
        print("Error: You cannot divide by zero.")

divide(10, 2)
divide(10, 0)

# End of Session 😉
