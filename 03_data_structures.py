# Data Structures
# Data structures are used to store and organize data in a computer so that it can be used efficiently.
# Python has four built-in data structures: List, Tuple, Set, and Dictionary.

# 1. Lists
# Lists are used to store multiple items in a single variable.
# Lists are created using square brackets [].
# Characteristics: Ordered, Mutable (changeable), Allow Duplicates.

my_list = ["apple", "banana", "cherry"]
print(my_list)

# Access Items
print(my_list[1]) # banana

# Change Item Value
my_list[1] = "blackcurrant"
print(my_list)

# List Methods
my_list.append("orange") # Adds an element at the end of the list
print(my_list)

my_list.insert(1, "blueberry") # Adds an element at the specified position
print(my_list)

my_list.remove("blackcurrant") # Removes the item with the specified value
print(my_list)

my_list.pop() # Removes the last item
print(my_list)


# 2. Tuples
# Tuples are used to store multiple items in a single variable.
# Tuples are created using round brackets ().
# Characteristics: Ordered, Immutable (unchangeable), Allow Duplicates.

my_tuple = ("apple", "banana", "cherry")
print(my_tuple)

# Access Items
print(my_tuple[1]) # banana

# Tuples are unchangeable, so you cannot add or remove items once created.
# However, you can convert the tuple into a list, change the list, and convert the list back into a tuple.

y = list(my_tuple)
y.append("orange")
my_tuple = tuple(y)
print(my_tuple)


# 3. Sets
# Sets are used to store multiple items in a single variable.
# Sets are created using curly brackets {}.
# Characteristics: Unordered, Unindexed, No Duplicates.

my_set = {"apple", "banana", "cherry"}
print(my_set)

# Add Items
my_set.add("orange")
print(my_set)

# Remove Items
my_set.remove("banana")
print(my_set)

# Note: Sets are unordered, so you cannot be sure in which order the items will appear.


# 4. Dictionaries
# Dictionaries are used to store data values in key:value pairs.
# Dictionaries are created using curly brackets {}.
# Characteristics: Ordered (since Python 3.7), Mutable, No Duplicates (keys).

my_dict = {
  "brand": "Ford",
  "model": "Mustang",
  "year": 1964
}
print(my_dict)

# Access Items
print(my_dict["model"])

# Change Values
my_dict["year"] = 2020
print(my_dict)

# Add Items
my_dict["color"] = "red"
print(my_dict)

# Remove Items
my_dict.pop("model")
print(my_dict)


# Exercise
# Create a list of 5 numbers.
# Print the sum of all numbers in the list.
# Create a dictionary representing a person (name, age, city).
# Print the person's name.

numbers = [10, 20, 30, 40, 50]
print(sum(numbers))

person = {
    "name": "Mirza Ali Baig",
    "age": 20,
    "city": "Hyderabad"
}
print(person["name"])

# End of Session 😉
