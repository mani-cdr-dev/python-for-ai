'''
Python is dynamically typed—variables can hold any type and change types at runtime. Type hints let you explicitly declare what types your variables,
 function parameters, and return values are expected to be. They improve code readability, give your IDE much smarter autocomplete, and let static type checkers catch bugs before your code ever runs.
'''

# 1. Basic Function & Variable Annotations

# Add : type after a parameter or variable name,
# and -> type before the colon for a function's return value.

# Variable annotations (usually optional when the type is obvious)
age: int = 25
name: str = "Alice"
is_active: bool = True

# Function annotations
def greet(name: str, times: int = 1) -> str:
    return f"Hello, {name}! " * times

# Functions that don't return anything use -> None
def log_message(msg: str) -> None:
    print(f"[LOG] {msg}")

#2. Collections (Python 3.9+ Syntax)
# In modern Python (3.9+), you can use built-in collection names directly with square brackets to specify what is inside them:
scores: list[int] = [85, 92, 78]
prices: dict[str, float] = {"apple": 1.2, "banana": 0.5}
unique_ids: set[int] = {101, 102, 103}

# Fixed-length tuple (exact types per position)
user: tuple[str, int] = ("Alice", 28)

# Variable-length tuple of one type
coords: tuple[float, ...] = (1.5, 2.3, 4.8)

#3. Union & Optional Types (Python 3.10+ Syntax)
# Use the | (pipe) operator when a value can be more than one type, or when it might be None.
# Can be either an int or a float
def double(value: int | float) -> int | float:
    return value * 2

# Optional value: either a str or None
def find_user(user_id: int) -> str | None:
    users = {1: "Alice", 2: "Bob"}
    return users.get(user_id)