from dataclasses import dataclass
'''
Python has three commonly used types of methods in OOP:
1. Instance Methods
2. Class Methods
3. Static Methods
'''
'''
1. Instance Methods
An instance method operates on the data of a particular object.

It takes self as its first parameter.
'''
class Student:
    def __init__(self, name, marks):
        self.name = name
        self.marks = marks
    def display(self):
        print("Name:", self.name)
        print("Marks:", self.marks)

s1 = Student("Manii", 95)
s1.display()

'''
2. Class Methods
A class method operates on class-level data.
It uses the @classmethod decorator and takes cls as its first parameter.

- @classmethod identifies a class method.
- cls refers to the class itself.
'''
class Phone:
    company = "Oppo"

    @classmethod
    def changeCompany(cls,new_brand):
        cls.company = new_brand
ph1 = Phone()
ph2 = Phone()
Phone.changeCompany("Samsung")
print(ph1.company)
print(ph2.company)

'''
3. Static Methods
A static method does not require access to instance variables or class variables.
It is declared using @staticmethod.
Related utility operations
'''
class Calculator:

    @staticmethod
    def add(a, b):
        return a + b
result = Calculator.add(10, 20)
print(result)


class DataValidator:
    def __init__(self):
        self.errors = []

    def validate_email(self, email):
        if "@" not in email:
            self.errors.append(f"Invalid email: {email}")
            return False
        return True

    def validate_age(self, age):
        if age < 0 or age > 150:
            self.errors.append(f"Invalid age: {age}")
            return False
        return True

    def get_errors(self):
        return self.errors

# Use the validator
validator = DataValidator()

# Notice: we don't pass self, just the email
validator.validate_email(email="bad-email")
validator.validate_age(age=200)

# Or using positional arguments
validator.validate_email("another-bad-email")
validator.validate_age(150)

print(validator.get_errors())
# ['Invalid email: bad-email', 'Invalid age: 200', 'Invalid email: another-bad-email']


'''
@dataclass (Eliminating Boilerplate):

Introduced in Python 3.7, @dataclass automatically generates __init__, __repr__, and __eq__
 for classes whose main job is storing data.
'''
@dataclass
class Student:
    name:str

    rollno:int
    grade:str = "A" #Default

s1 = Student("Manii",14)
print(s1.name)
