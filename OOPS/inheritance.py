#Single Inheritance
class Animal:
    def __init__(self,name,eatType):
        self.name = name
        self.eatType = eatType

    def eat(self):
        print(f"{self.name} is Eating!")

    def Vorous(self):
        print(f"The {self.name} is {self.eatType}!")

class Dog(Animal):
    def __init__(self, name, eatType,dog_name):
        # super() is used to call the Constructor of parent class
        super().__init__(name, eatType)
        self.dog_name = dog_name

    def sound(self)->str:
        print(f"{self.dog_name} goes Woof Woof!!")


dog1 = Dog("Dog","Omnivorous","Shero")

dog1.eat()
dog1.Vorous()
dog1.sound()


#multilevel Inheritance
class Spacecraft(): #GrandParent
    def __init__(self,name:str,power_watts:int):
        self.name = name
        self.power_watts = power_watts

    def telemetry(self) -> str:
        return f"[{self.name}] Power: {self.power_watts}W"

class PlanetaryRover(Spacecraft): #Parent
    def __init__(self, name:str, power_watts:int,wheels:int):
        super().__init__(name, power_watts)
        self.wheels = wheels

    def drive(self,meters:int) -> str:
        return f"{self.name} drove {meters}m on {self.wheels} wheels."

class CoreDrillingRover(PlanetaryRover): #Child
    def __init__(self, name:str, power_watts:int, wheels:int,max_depth_cm: int):
        super().__init__(name, power_watts, wheels)
        self.max_depth_cm = max_depth_cm

    def collect_core(self) -> str:
        return f"{self.name} drilled a {self.max_depth_cm}cm rock Sample"

perseverance = CoreDrillingRover("Perseverance", 110, 6, 6)
print(perseverance.telemetry())    # Inherited from Spacecraft
print(perseverance.drive(15))      # Inherited from PlanetaryRover
print(perseverance.collect_core()) # Defined in CoreDrillingRover


# Multiple Inheritance & Mixins
'''
Python allows a class to inherit from more than one parent. The cleanest way to use this is with Mixins—small classes that add a single, reusable capability without acting as a full standalone object.
'''

