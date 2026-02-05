# 1. Shape Area Calculation (Using Abstract Base Classes)
from abc import ABC, abstractmethod
class Shape(ABC):
    @abstractmethod
    def area(self):
        pass

class Rectangle(Shape):
    def area(self, length, width):
        area = length * width
        print(f"The area of the rectangle is {area}.")

class Circle(Shape):
    def area(self, radius):
        area = 3.14 * radius**2
        print(f"The area of the circle is {area}.")

class Triangle(Shape):
    def area(self, base, height):
        area = 1/2 * base * height
        print(f"The area of the triangle is {area}.")

rectangle = Rectangle()
circle = Circle()
triangle = Triangle()

rectangle.area(5, 10)
circle.area(7)
triangle.area(2, 4)