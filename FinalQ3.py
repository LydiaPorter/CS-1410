from abc import ABC, abstractmethod
class Business:
    def __init__(self, className):
        self.className = className
    @abstractmethod
    def start_workday():
        print("Starting the workday.")
    @abstractmethod
    def end_workday():
        print("Ending the workday.")

class Subclass1(Business):
    def start_workday(self):
       print(f"Starting workday for {self.className}!")
    def end_workday(self):
        print(f"Ending workday for {self.className}!")

class Subclass2(Business):
    def start_workday(self):
        print(f"Starting workday for {self.className}!")
    def end_workday(self):
        print(f"Ending workday for {self.className}!")

business1 = Subclass1("Subclass1")
business1.start_workday()
business1.end_workday()

business2 = Subclass2("Subclass2")
business2.start_workday()
business2.end_workday()