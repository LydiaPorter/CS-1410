# Question 1
from abc import ABC, abstractmethod
class Device:
    def __init__(self, brand):
        self.brand = brand

    @abstractmethod
    def show_info():
        print("info")
class Phone(Device):
    def show_info(self):
        print(f"Your device is a(n) {self.brand} smartphone.")
class Tablet(Device):
    def show_info(self):
        print(f"Your device is a(n) {self.brand} tablet.")
class Laptop(Device):
    def show_info(self):
        print(f"Your device is a(n) {self.brand} laptop.")

device1 = Phone(input("Please enter the brand of your phone: "))
device1.show_info()

device2 = Tablet(input("Please enter the brand of your tablet: "))
device2.show_info()

device3 = Laptop(input("Please enter the brand of your laptop: "))
device3.show_info()