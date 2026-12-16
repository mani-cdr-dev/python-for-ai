'''
When you build classes whose main job is storing data (like a User, Product, or Point), writing __init__, __repr__, and __eq__ over and over gets
repetitive. The @dataclass decorator (from Python's built-in dataclasses module) uses the type hints you just learned in Topic 8 to auto-generate all of
that boilerplate for you.
'''

# Regular Class vs. @dataclass
'''
# Without dataclass: lots of boilerplate
class Product:
    def __init__(self, name: str, price: float, in_stock: bool = True):
        self.name = name
        self.price = price
        self.in_stock = in_stock

    def __repr__(self):
        return f"Product(name={self.name!r}, price={self.price!r}, in_stock={self.in_stock!r})"

    def __eq__(self, other):
        if not isinstance(other, Product):
            return NotImplemented
        return (self.name, self.price, self.in_stock) == (other.name, other.price, other.in_stock)
'''
#With @dataclass, the exact same class takes 5 lines:
from dataclasses import dataclass,field

@dataclass
class Product:
    name: str
    price: float
    in_stock: bool = True

p1 = Product("Keyboard", 49.99)
p2 = Product("Keyboard", 49.99)

print(p1)        # Product(name='Keyboard', price=49.99, in_stock=True)
print(p1 == p2)  # True (compares values, not memory addresses)


#Mutable Defaults (field(default_factory=...))
'''
You cannot assign a mutable default like tags: list[str] = [] directly in a dataclass—Python will raise a ValueError to prevent all instances from accidentally sharing the same list.

Use field(default_factory=list) so each instance gets its own fresh list:
'''
@dataclass
class ShoppingCart:
    owner: str
    items: list[str] = field(default_factory=list)

cart1 = ShoppingCart("Alice")
cart2 = ShoppingCart("Bob")
cart1.items.append("Book")

print(cart1.items)  # ['Book']
print(cart2.items)  # [] (completely separate)

'''
3. Useful @dataclass Options:-

You can customize how a dataclass behaves by passing arguments to the decorator:

frozen=True: Makes instances immutable (read-only). Attempting to modify a field raises FrozenInstanceError. Frozen dataclasses can also be used as dictionary keys or inside sets.

order=True: Generates <, <=, >, and >= methods so you can sort instances (compares fields in the order they are defined).

slots=True (Python 3.10+): Reduces memory footprint and speeds up attribute access by using __slots__ under the hood.
'''
@dataclass(frozen=True, order=True)
class Version:
    major: int
    minor: int

v1 = Version(1, 2)
v2 = Version(2, 0)

print(v1 < v2)   # True
# v1.major = 3   -> Raises FrozenInstanceError

'''
4. Validation & Computed Fields (__post_init__):-

Because @dataclass writes __init__ for you, Python provides a special __post_init__ hook that runs immediately after __init__ finishes.
It is ideal for validating inputs or computing derived fields:
'''
@dataclass
class Rectangle:
    width: float
    height: float
    area: float = field(init=False)  # Not passed to __init__

    def __post_init__(self):
        if self.width <= 0 or self.height <= 0:
            raise ValueError("Dimensions must be positive.")
        self.area = self.width * self.height

r = Rectangle(4, 5)
print(r)  # Rectangle(width=4, height=5, area=20)

@dataclass
class Student:
    name : str
    grades: list[int] =  field(default_factory=list)#Calls list() every time a new Student is created without grades, ensuring s1 and s2 never share the same list.

    def average(self) -> float:
        if not self.grades :
            return 0.0
        return sum(self.grades)/len(self.grades)

#Regular methods work normally: Dataclasses are still standard Python classes, so you can add methods like average() directly inside them.

@dataclass(frozen=True)
class Point:
    x:float
    y:float

    def __pos_init__(self):
        if self.x < 0 or self.y<0:
            raise ValueError("Coordinate points are never be negitive")
