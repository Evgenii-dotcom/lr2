from abc import ABC, abstractmethod
import math

class Shape(ABC):  
    @abstractmethod
    def area(self):
        pass    

    @abstractmethod
    def perimeter(self):
        pass    
        
    def __str__(self):
        return f"{self.__class__.__name__}: площадь={self.area():.2f}, периметр={self.perimeter():.2f}"


class Rectangle(Shape): 
    def __init__(self, width, height):
        self.width = width
        self.height = height

    def area(self):
        return self.width * self.height 

    def perimeter(self):
        return 2 * (self.width + self.height)


class Circle(Shape):  
    def __init__(self, radius):
        self.radius = radius

    def area(self):
        return math.pi * self.radius ** 2

    def perimeter(self):
        return 2 * math.pi * self.radius

class Triangle(Shape):
    def __init__(self, side):
        self.side = side 

    def area(self):
        return (math.sqrt(3) / 4) * self.side ** 2

    def perimeter(self):
        return 3 * self.side


rectangle = Rectangle(5, 3)
circle = Circle(4)
triangle = Triangle(6)
    
print(rectangle)
print(circle)
print(triangle)
