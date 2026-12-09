# Module: A single Python file (like math.py)
# Package: A folder containing multiple modules
# Function: A reusable block of code (like print() or sqrt())
# Class: A blueprint for creating objects (we’ll cover this later)

# Pattern 1: Import the whole module
import math
# Now use: math.sqrt(16)

# Pattern 2: Import specific items from a module
from math import sqrt, pi
# Now use: sqrt(16)

'''Common Built in Functions'''
# Date and time
import datetime
today = datetime.date.today()
print(today)  # 2024-01-15

# Operating system
import os
current_dir = os.getcwd()
print(current_dir)

# JSON data
import json
data = {"name": "Alice", "age": 30}
json_string = json.dumps(data)

