class Car:
  def __init__(self, brand, model, year, mileage):
    self.brand = brand
    self.model = model
    self.year = year
    self.mileage = mileage

  def display_info(self):
      print(f"{self.brand} {self.model} {self.year} {self.mileage}")

class ElectricCar(Car): # create a new class ElectricCar that inherits from the Car class
  def __init__(self, brand, model, year, mileage, battery):
     super().__init__(brand, model, year, mileage) # get information from the parent class, Car, using super()
     self.battery_capacity = battery
  
  def display_info(self):
    print(f"{self.brand} {self.model} {self.year} {self.mileage} {self.battery_capacity}%")

# instantiate two objects of the electric car class
electricCar1 = ElectricCar("Tesla", "Model 3", 2025, 5000, 100)
electricCar2 = ElectricCar("Audi", "Q8 e-tron", 2025, 20000, 75)

car1 = Car("Toyota", "Sienna", 2023, 10000.86)
car2 = Car("Honda", "Pilot", 2015, 105000.78)
car3 = Car("Ford", "F150", 2005, 205070.31)

car1.display_info()
car2.display_info()
car3.display_info()

electricCar1.display_info()
electricCar2.display_info()