class Animal:
    def make_sound(self):
        print("Animal makes a sound")
class Lion(Animal): # Lion inherits from Animal
    def roar(self):
        print("Lion roars")

instance = Lion()

class Parent: 
    def func1(self):
        print("This is a parent function.")

# Child inherits from parent
class Child(Parent):
    def func2(self):
        print("This is a child function.")

# create an instance/object of the child class
c = Child()
c.func1()
c.func2()

# multiple inheritance
class Mom:
    def mom_method(self):
        print("this is the mom's method.")
class Dad:
    def dad_method(self):
        print("This is the dad's method.")
class Child(Mom, Dad):
    def child_method(self):
        print("This is the child's method.")


# multi-level inheritance
class Grandparent:
    def grandparentMethod(self):
        print("This is the grandparent method.")
class Parent(Grandparent):
    def parentMethod(self):
        print("This is the parent method.")
class Child(Parent):
    def childMethod(self):
        print("This is the child method.")

c = Child()
c.grandparentMethod()
c.parentMethod()
c.childMethod()

# hierarchical 
class Animal:
    def speak(self):
        print("Animal speaks")
class Cat(Animal):
    def meow(self):
        print("Cat meows")
class Dog(Animal):
    def bark(self):
        print("Dog barks")

# Problem 1
class Shape:
    def area(self):
       pass
class Rectangle(Shape):
    def __init__(self, length, width):
        self.length = length
        self.width = width

    def area(self):
        return self.length * self.width

class Circle(Shape):
    def __init__(self, radius):
        self.radius = radius
    
    def area(self):
        return 3.14 * self.radius * self.radius


# Problem 2
class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age

class Student(Person):
    def display_info(name, age):
        print("Student:  {self.name}, Age: {self.age}")

class Teacher(Person):
    def display_info(name, age):
        print("Teacher:  {self.name}, Age: {self.age}")
    
# Problem 3
class Vehicle:
    def __init__(self, make, model):
        self.make = make
        self.model = model
class Car(Vehicle):
    def display_details(make, model):
        print("Car: {self.make}, {self.model}")
class Motorcycle(Vehicle):
    def display_details(make, model):
        print("Motorcycle: {self.make}, {self.model}")

car1 = Car("Toyota", "Camry")
moto1 = Motorcycle("Harley Davidson", "Model")

# In-Class Practice Problem 1
class Shape:
    def area(self):
        pass

class Rectangle(Shape):
    def __init__(self, length, width):
        self.length = length
        self.width = width
    def area(length, width):
        return length * width

class Circle(Shape):
    def __init__(self, radius):
        self.radius = radius
    def area(self):
        return 3.14 * self.radius * self.radius

# In-Class Practice Problem 2
class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age 
class Employee(Person):  
    def __init__(self, name, age):
        self.name = name
        self.age = age
    def display_info():
        print("Employee: {self.name}, Age: {self.age}")