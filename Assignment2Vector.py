# 2. Vector Addition (Using Operator Overloading)
class Vector:
    def __init__(self, x, y):
        self.x = x
        self.y = y 
        
    def __add__(self, other):
        # add x-coordinates together and y-coordinates together
        return Vector(self.x + other.x, self.y + other.y)

v1 = Vector(2, 6)
v2 = Vector(4, 10)
v3 = v1 + v2
print(f"The vector's coordinates are {v3.x}, {v3.y}.")