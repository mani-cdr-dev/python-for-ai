'''
As your projects grow beyond a single script, putting everything in one file
becomes hard to read, test, and maintain. Modules and packages let you split
your code into logical, reusable files and folders
'''

#Module:
#A module is simply any .py file containing Python code (functions, classes, variables).
'''
Suppose you create a file called math_utils.py:
# math_utils.py
PI = 3.14159

def circle_area(radius):
    return PI * radius ** 2

you can use it in another file (main.py) in the same folder using different import styles:
# 1. Import the whole module (cleanest, avoids name collisions)
import math_utils
print(math_utils.circle_area(5))

# 2. Import specific items
from math_utils import circle_area, PI
print(circle_area(5))

# 3. Import with an alias (common for long names, e.g., import pandas as pd)
import math_utils as mu
print(mu.circle_area(5))
'''

# The if __name__ == "__main__": Guard
'''
The if __name__ == "__main__": guard ensures that specific code in a Python file
runs only when the file is executed directly, and not when it is imported as a module into another file.


How It Works -

Whenever Python reads a file, it automatically creates a built-in variable called __name__.
Its value depends on how the file is used:
• Run directly (python math_utils.py). Python sets __name__ to "__main__". The if condition evaluates to True,
and the code inside the block executes.
• Imported (import math_utils). Python sets __name__ to the module's filename without .py (e.g., "math_utils").
The if condition evaluates to False, and the block is skipped

Without this guard, any top-level print() or test code inside math_utils.py will run every time another file imports it.
'''


#What is a Package?
'''
A package is a folder that groups related modules together. Including an __init__.py file inside
the folder marks it as a regular Python package (and lets you control what gets exposed when someone imports the package).

my_shop/
├── main.py
└── billing/
    ├── __init__.py
    ├── tax.py
    └── discount.py

Importing from a package (main.py):

from billing.tax import calculate_tax
from billing import discount

Exposing shortcuts in billing/__init__.py:
If you put from .tax import calculate_tax inside billing/__init__.py, callers can write a shorter import:

from billing import calculate_tax

Role of __init__.py: It can be completely empty, or it can run initialization code
when the package is first imported. It is also used to expose specific functions at the
package level so users don't have to dig into submodules.

'''

#Absolute vs. Relative Imports:
'''
When files inside the same package need to import each other, you have two choices:

Absolute import (specifies the full path from the project root—generally preferred for clarity):
from billing.tax import calculate_tax

Relative import (uses . for the current folder and .. for the parent folder—useful inside self-contained packages):
from .tax import calculate_tax
'''

# Related Package tools:
'''

4. Related Package Topics

• __all__ variable: Placed inside __init__.py (or a module) as a list of strings (e.g., __all__ = ["tax", "payroll"]). It defines the public interface and controls what gets imported if someone runs from finance import *.
• __main__.py: Adding a __main__.py file inside a package folder allows the entire package to be executed directly from the command line using python -m finance.
• Subpackages: Packages can be nested infinitely (e.g., finance/reports/annual.py), with each subfolder containing its own __init__.py.
• Distribution Packages (pip & PyPI): In everyday Python, "package" also refers to installable third-party libraries (like pandas or requests) managed via pip and packaged with a pyproject.toml file.
'''

#Standard Library vs. Third-Party Packages
'''
Python organizes code into three tiers:

-> Your own modules/packages (files in your project).

-> Standard Library (built into Python—json, csv, pathlib, datetime, math, random).

-> Third-Party Packages (installed from PyPI using pip, like requests or pytest, typically isolated per project inside a virtual environment via python -m venv .venv)
'''