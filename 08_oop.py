# Object Oriented Programming (OOP)
# Python is an object oriented programming language.
# Almost everything in Python is an object, with its properties and methods.
# A Class is like an object constructor, or a "blueprint" for creating objects.

# 1. Create a Class
# To create a class, use the keyword class.

class MyClass:
    x = 5

# 2. Create Object
# Now we can use the class named MyClass to create objects.

p1 = MyClass()
print(p1.x)

# 3. The __init__() Function
# All classes have a function called __init__(), which is always executed when the class is being initiated.
# Use the __init__() function to assign values to object properties.

class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age

p1 = Person("Mirza", 20)

print(p1.name)
print(p1.age)

# 4. Object Methods
# Objects can also contain methods. Methods in objects are functions that belong to the object.

class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def myfunc(self):
        print("Hello my name is " + self.name)

p1 = Person("Mirza", 20)
p1.myfunc()

# 5. The self Parameter
# The self parameter is a reference to the current instance of the class, and is used to access variables that belong to the class.
# It does not have to be named self, you can call it whatever you like, but it has to be the first parameter of any function in the class.

# 6. Inheritance
# Inheritance allows us to define a class that inherits all the methods and properties from another class.
# Parent class is the class being inherited from, also called base class.
# Child class is the class that inherits from another class, also called derived class.

# Create a Parent Class
class Person:
    def __init__(self, fname, lname):
        self.firstname = fname
        self.lastname = lname

    def printname(self):
        print(self.firstname, self.lastname)

# Create a Child Class
class Student(Person):
    pass

x = Student("Mike", "Olsen")
x.printname()

# 7. Add __init__() to Child Class
# When you add the __init__() function, the child class will no longer inherit the parent's __init__() function.
# To keep the inheritance of the parent's __init__() function, add a call to the parent's __init__() function.

class Student(Person):
    def __init__(self, fname, lname, year):
        super().__init__(fname, lname)
        self.graduationyear = year

    def welcome(self):
        print("Welcome", self.firstname, self.lastname, "to the class of", self.graduationyear)

x = Student("Mike", "Olsen", 2024)
x.welcome()


# Exercise
# Create a class 'Car' with properties 'brand' and 'model'.
# Create a method 'drive' that prints "The [brand] [model] is driving."
# Create an object of the class and call the method.

class Car:
    def __init__(self, brand, model):
        self.brand = brand
        self.model = model
    
    def drive(self):
        print(f"The {self.brand} {self.model} is driving.")

my_car = Car("Toyota", "Corolla")
my_car.drive()

# End of Session 😉
