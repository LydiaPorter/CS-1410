class Vehicle:
	def __init__(self, make, model):
		self.make = make
		self.model = model
	
class Car(Vehicle):
	def display_details(self):
		print(f"Car: {self.make} {self.model}")
	
class Motorcycle(Vehicle):
	def display_details(self):
		print(f"Motorcycle: {self.make} {self.model}")

car1 = Car("Toyota", "Camry")
moto1 = Motorcycle("Harley Davidson", "Fat Boy")
car1.display_details()
moto1.display_details()