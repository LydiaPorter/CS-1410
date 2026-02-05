from abc import abstractmethod

class Device:
    @abstractmethod
    def show_info():
        print("device info")
    
class Phone(Device):
    def show_info(self):
        brand = input("Enter the brand for your cellphone: ")
        print(f"A cellphone is a small handheld device. The brand of your cellphone is {brand}.")
        
class Tablet(Device):
    def show_info(self):
        brand = input("Enter the brand for your tablet: ")
        print(f"A tablet is a small device with a touchscreen. The brand of your tablet is {brand}.")          
           
class Laptop(Device):
    def show_info(self):
        brand = input("Enter the brand for your laptop: ")
        print(f"A laptop is a portable computer. The brand of your tablet is {brand}.")
        
cellphone = Phone()
cellphone.show_info()
tablet = Tablet()
tablet.show_info()
laptop = Laptop()
laptop.show_info()