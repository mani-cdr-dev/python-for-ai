#Abstraction is the process of hiding implementation details and showing only the essential features to the user.
'''
When you drive a car:
You don't need to understand the complete internal engine mechanism to drive it.
You only need to know how to use the available operations.
That's abstraction!

Python provides the abc module (Abstract Base Classes) to implement abstraction.
Two important concepts:
- Abstract Class
- Abstract Method
'''

'''
A. Abstract Class
An abstract class is a class that is designed to be inherited by other classes.
It cannot be instantiated directly if it contains abstract methods that haven't been implemented.

B. Abstract Method
An abstract method is a method declared in a parent class without providing its actual implementation.
Child classes must implement it before they can be instantiated.
'''

from abc import ABC,abstractmethod

# Abstract Class (The Blueprint)
class Shape(ABC):
    @abstractmethod
    def area(self):
        """Subclasses MUST implement this method"""
        pass

# Concrete Class 1
class Circle(Shape):
    def __init__(self,radius):
        self.radius = radius

    def area(self):
        return 3.14 * (self.radius)**2

# Concrete Class 2
class Rectangle(Shape):
    def __init__(self,length,breadth):
        self.length = length
        self.breadth = breadth

    def area(self):
        return self.length * self.breadth

# shp = Shape() ->  Raises TypeError: Can't instantiate abstract class!

crcle = Circle(19)
rectngl = Rectangle(20,7)

print(crcle.area())
print(rectngl.area())

# Just like methods, you can force subclasses to implement specific attributes
#  or @property getters/setters by combining @property with @abstractmethod.

class Vehicle(ABC):
    @property
    @abstractmethod
    def drive(self):
        pass

class Bike(Vehicle):
    @property
    def drive(self):
        return "Driver is driving the car"

bk = Bike()
print(bk.drive)

