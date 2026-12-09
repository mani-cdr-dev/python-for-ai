'''
Encapsulation is the process of combining data (variables) and methods into a
 single unit (class), while controlling how that data is accessed or modified.

 Unlike languages like Java or C++ that use strict keywords (public, private, protected), Python does not strictly enforce access restrictions at the language level. Instead, Python relies on a philosophy of "we are all consenting adults here" and uses underscore naming conventions to signal how attributes and methods should be treated


Public -> variable	->  Accessible everywhere (inside and outside the class) ->	Default in Python. Used for standard interfaces meant for external interaction.

Protected -> _variable -> Accessible inside the class and its subclasses. -> A convention signaling to developers: "Don't touch this from outside unless you know what you're doing."


Private ->	__variable ->	Accessible only within the class itself. ->	Triggers Name Mangling to prevent accidental access or overrides in subclasses.

'''

# Access Modifiers
class BankAccount:
    def __init__(self, owner, balance):
        self.owner = owner          # Public: anyone can see the owner
        self._account_type = "Savings"  # Protected: internal/subclass use
        self.__balance = balance    # Private: hidden from direct external access

    def show_details(self):
        # All three can be accessed freely inside the class
        print(f"Owner: {self.owner}, Type: {self._account_type}, Balance: {self.__balance}")

acc = BankAccount("Ravi", 5000)
print(acc.owner)           # Works: Ravi
print(acc._account_type)   # Works, but discouraged by convention
# print(acc.__balance)     # Raises AttributeError!
acc.show_details()

# Getters and Setters (Controlled Access)
'''
To safely read or modify private data, classes provide public methods known as Getters and Setters.
This allows you to add validation logic before updating a variable
'''
class Employee:
    def __init__(self,name,salary):
        self.name = name
        self.__salary = salary #Private member

    def get_salary(self):
        return self.__salary

    def set_salary(self,new_salary):
        if new_salary >0:
            self.__salary = new_salary
        else:
            print("The new Salary must be positive")

emp = Employee("Manii",90000)
emp.get_salary()
emp.set_salary(1000000)

#The @property Decorator (The "Pythonic" Way)
'''
Writing get_ and set_ methods feels like Java or C++. In Python,
 the preferred, idiomatic way to implement getters and setters is using the built-in @property decorator. It lets you access and validate private attributes using clean, standard dot notation.
'''
class Product:
    def __init__(self,price):
        self.__price = price

    @property
    def price(self):                
        #Getter: triggered when reading obj.price
        return self.__price

    @price.setter
    def price(self,value):
        #Setter: triggered when running obj.price = value
        if value > 0:
            self.__price = value
        else:
            raise ValueError("Price cannot be Negitive!")

    @price.deleter
    def price(self):
        #Deleter: triggered when running del obj.price
        print("Deleting price...")
        del self.__price

item = Product(1000)
print(item.price)
item.price = 6969


#Private Methods
class CoffeeMachine:
    def make_coffee(self):
        # Public interface
        self.__boil_water()
        self.__brew_beans()
        print("Coffee is ready!")

    def __boil_water(self):
        #internal hidden step
        return "Water is boiling..."

    def __brew_beans(self):
        #internal hidden step
        return "Brewing coffee beans.."

machine = CoffeeMachine()
machine.make_coffee()      # Works
# machine.__boil_water()   # Raises AttributeError