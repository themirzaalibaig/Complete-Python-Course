# File Handling
# File handling is an important part of any web application.
# Python has several functions for creating, reading, updating, and deleting files.

# 1. Open a File
# The key function for working with files in Python is the open() function.
# The open() function takes two parameters; filename, and mode.

# There are four different methods (modes) for opening a file:
# "r" - Read - Default value. Opens a file for reading, error if the file does not exist
# "a" - Append - Opens a file for appending, creates the file if it does not exist
# "w" - Write - Opens a file for writing, creates the file if it does not exist
# "x" - Create - Creates the specified file, returns an error if the file exists

# In addition you can specify if the file should be handled as binary or text mode
# "t" - Text - Default value. Text mode
# "b" - Binary - Binary mode (e.g. images)


# 2. Writing to an Existing File
# To write to an existing file, you must add a parameter to the open() function:
# "a" - Append - will append to the end of the file
# "w" - Write - will overwrite any existing content

# Using 'with' statement is best practice because it automatically closes the file.

with open("demofile.txt", "w") as f:
    f.write("Woops! I have deleted the content!")

with open("demofile.txt", "a") as f:
    f.write("\nNow the file has more content!")


# 3. Reading a File
# To open the file, use the built-in open() function.
# The open() function returns a file object, which has a read() method for reading the content of the file.

with open("demofile.txt", "r") as f:
    print(f.read())

# Read Only Parts of the File
# By default the read() method returns the whole text, but you can also specify how many characters you want to return:

with open("demofile.txt", "r") as f:
    print(f.read(5))

# Read Lines
# You can return one line by using the readline() method:

with open("demofile.txt", "r") as f:
    print(f.readline())


# 4. Deleting a File
# To delete a file, you must import the OS module, and run its os.remove() function.

import os

if os.path.exists("demofile.txt"):
    os.remove("demofile.txt")
else:
    print("The file does not exist")


# Exercise
# Create a file named "my_data.txt".
# Write your name and age to it on separate lines.
# Read the file and print each line.
# Finally, delete the file.

filename = "my_data.txt"

with open(filename, "w") as f:
    f.write("Name: Mirza Ali Baig\n")
    f.write("Age: 20\n")

with open(filename, "r") as f:
    for line in f:
        print(line.strip())

# Clean up
if os.path.exists(filename):
    os.remove(filename)

# End of Session 😉
