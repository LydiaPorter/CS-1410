#Question 1
class Pizza:
    def __init__(self, dough, sauce, topping, cheese):
        self.dough = dough
        self.sauce = sauce
        self.topping = topping
        self.cheese = cheese

    def display_info(self):
        print(f"Your pizza has {self.dough} dough, {self.sauce} sauce, {self.topping}, and {self.cheese}.")

class DessertPizza(Pizza):
    def __init__(self, dough, sauce, fruit):
        self.dough = dough
        self.sauce = sauce
        self.fruit = fruit
    def display_info(self):
        print(f"Your pizza has {self.dough} dough, {self.sauce} sauce, and {self.fruit}.")

pizza1 = Pizza("Classic", "Tomato", "Pepperoni", "Cheese")
#pizza1.display_info()

dessertPizza1 = DessertPizza("sugar cookie", "frosting", "strawberries")
#dessertPizza1.display_info()

#Question 2
class Matrix:
    def __init__(self, m, n):
        self.m = m
        self.n = n
    def __mul__(self):
       return Matrix(matrix1 * 2 )

# create instances        
matrix1 = Matrix[[1, 1, 1], [3, 4, 7, 9]]
matrix2 = Matrix[[2, 3], [5, 1, 2]]

#Question 3
class Bank:
    def __init__(self, balance, new_amount):
        self.balance = balance
        self.new_amount = new_amount

    def add(self):
        self.balance = self.balance + self.new_amount
        print(f"Your new balance after adding ${self.new_amount} is ${self.balance}.")

    def remove(self):
        self.balance = self.balance - self.new_amount
        print(f"Your new balance after subtracting ${self.new_amount} is ${self.balance}.")

bank1 = Bank(150, 10)
#bank1.add()
#bank1.remove()

from abc import ABC, abstractmethod
class Business(ABC):
    @abstractmethod
    def start_workday():
        print("Starting the workday.")
    @abstractmethod
    def end_workday():
        print("Starting the workday.")

class Subclass1(Business):
    def start_workday(self):
        print("Starting the workday for Subclass1.")
    def end_workday(self):
        print("Ending the workday for Subclass1.")
class Subclass2(Business):
    def start_workday(self):
        print("Starting the workday for Subclass1.")
    def end_workday(self):
        print("Ending the workday for Subclass2.")

subclass1Instance = Subclass1()
subclass1Instance.start_workday()
subclass1Instance.end_workday()
    
subclass2Instance = Subclass2()
subclass1Instance.start_workday()
subclass1Instance.end_workday()