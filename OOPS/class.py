# The __init__() method is a special method in Python classes.
# It is commonly called the constructor, and its primary purpose is to
#  initialize an object's attributes when an object is created.

class Student:
    def __init__(self,name,subj):
        self.name = name
        self.subj = subj

    def display(self):
        print(f"The Subject of {self.name} is {self.subj}")

s1 = Student("Manii","DataScienceWithPython")
s2  = Student("Mahanth","MERN")
s1.display()
s2.display()

class Dog:
    def __init__(self, name, breed):
        self.name = name
        self.breed = breed

# Create dog objects - using positional arguments
dog1 = Dog("Buddy", "Golden Retriever")
dog2 = Dog("Max", "Beagle")

# Or with named arguments (clearer)
dog3 = Dog(name="Charlie", breed="Poodle")

print(dog1.name)   # Buddy
print(dog2.breed)  # Beagle

# Self represents the current object, it is used to initialize the parameters passed to the class.
# With the help of slef, we can access the attributes and methods of the class in python.

#self is not a Python keyword. It is a naming convention,
#  but you should always use self in normal Python OOP code

'''
In the context of AI, classes specifically help you:
- Build clean interfaces to APIs
- Manage complex data pipelines
- Create reusable components
- Organize stateful operations
'''