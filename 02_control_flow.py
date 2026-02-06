# Control Flow
# Control flow is the order in which individual statements, instructions, or function calls are executed or evaluated.
# In Python, we use conditional statements and loops to control the flow of execution.

# 1. Conditional Statements
# Conditional statements are used to perform different actions based on different conditions.
# In Python, we use the if, elif, and else keywords for conditional statements.

# Syntax:
# if condition:
#     # code to execute if condition is True
# elif another_condition:
#     # code to execute if another_condition is True
# else:
#     # code to execute if none of the above conditions are True

# Example
age = 18

if age < 18:
    print("You are a minor.")
elif age == 18:
    print("You just became an adult!")
else:
    print("You are an adult.")

# Nested If
# You can can have if statements inside if statements, this is called nested if statements.

x = 41

if x > 10:
    print("Above ten,")
    if x > 20:
        print("and also above 20!")
    else:
        print("but not above 20.")
else:
    print("Not above ten.")

# Exercise
# Create a variable 'score' and assign a value to it.
# Print "Grade A" if score is >= 90
# Print "Grade B" if score is >= 80
# Print "Grade C" if score is >= 70
# Print "Fail" otherwise.

score = int(input("Enter your score: "))

if score < 0 or score > 100:
    print("Invalid score.")
elif score >= 90:
    print("Grade A")
elif score >= 80:
    print("Grade B")
elif score >= 70:
    print("Grade C")
elif score >= 60:
    print("Pass")
else:
    print("Fail")


# 2. Loops
# Loops are used to iterate over a sequence (list, tuple, dictionary, set, or string) or execute a block of code multiple times.

# a. While Loop
# The while loop executes a set of statements as long as a condition is true.

# Example
i = 1
while i < 6:
    print(i)
    i += 1

# b. For Loop
# The for loop is used for iterating over a sequence.


# Example
fruits = ["apple", "banana", "cherry"]
for x in fruits:
    print(x)

# Example
items = input("Enter a list of items separated by commas: ")
items_list = [item.strip() for item in items.split(',')]

for x in items_list:
    print(x)


# Range() Function
# To loop through a set of code a specified number of times, we can use the range() function.
# The range() function returns a sequence of numbers, starting from 0 by default, and increments by 1 (by default), and ends at a specified number.

for x in range(6):
    print(x) # Prints 0 to 5

for x in range(2, 6):
    print(x) # Prints 2 to 5

for x in range(2, 30, 3):
    print(x) # Prints 2, 5, 8, ... (increment by 3)


# 3. Loop Control Statements
# Loop control statements change execution from its normal sequence.

# a. Break Statement
# With the break statement we can stop the loop even if the while condition is true.

i = 1
while i < 6:
    print(i)
    if i == 3:
        break
    i += 1

# b. Continue Statement
# With the continue statement we can stop the current iteration, and continue with the next.

i = 0
while i < 6:
    i += 1
    if i == 3:
        continue
    print(i)

# c. Pass Statement
# The pass statement is a null operation; nothing happens when it executes.
# It is used as a placeholder for future code.

for x in [0, 1, 2]:
    pass # cannot be empty


# Exercise
# Print all even numbers from 1 to 20 using a for loop.

for i in range(1, 21):
    if i % 2 == 0:
        print(i)


# Exercise
# Check if a number is prime or not.

num = int(input("Enter a number: "))

if num > 1:
    for i in range(2, int(num/2)+1):
        if (num % i) == 0:
            print(num, "is not a prime number")
            break
    else:
        print(num, "is a prime number")
else:
    print(num, "is not a prime number")



# End of Session 😉
