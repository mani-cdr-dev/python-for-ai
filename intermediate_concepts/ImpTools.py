'''
Lambda, Map, Filter & Zip.

These four tools form the core of Python's functional programming style.
They let you transform, filter, and combine data without writing full def functions or manual index-based loops.
'''


# 1. lambda functions:
'''
A lambda is a small, single-expression function without a name.
It automatically returns the result of its expression (no return keyword needed).
It is best used for short, throwaway operations where writing a full
def function feels unnecessarily bulky.

Syntax: lambda arguments: expression
'''
def add(x,y):
    return x+y

add_lambda = lambda x,y : x+y
print(add_lambda(14,19))

status = lambda age,name: f"{name} is Adult" if age >= 18 else f"{name} is Teen"
print(status(19,"Manii"))

grade_det = [("Manii",8.8),("Karthik",9),("Shiva",8.8),("xyz",8.3)]
updatd_lis = sorted(grade_det,key = lambda grade_det : grade_det[1])
print(updatd_lis)

# 2. map() (Transform Every Item)
'''
The map() function in Python applies a given function to every item
in an iterable (like a list or tuple) and returns a map object
containing the transformed results. It lets you process data across
an entire collection cleanly without writing an explicit for loop.

Syntax: map(function, iterable)
• function. The function to execute on each item (often a lambda or a
standard def function—passed without parentheses).
• iterable. One or more sequences (like a list, tuple, or set) whose
items will be passed into the function.
• Return value. Returns a lazy map iterator, not a list. You
typically wrap it in list() or tuple() to see or store the actual values.

'''

fruits = ["apple","banana","grapes"]
uppr_bound = list(map(lambda x: x.upper(),fruits))
print(uppr_bound)

numbs  = [1,2,3,4,5]
squar_numbs = list(map(lambda x: x**2,numbs))
print(squar_numbs)

import math

squr_numbs = [34, 21, 45, 16, 9]
squrRoot_nums = list(map(lambda x: math.sqrt(x), squr_numbs))

print(squrRoot_nums)

#map() works directly with Python's built-in functions like int(), str(), or len().
raw_inputs = ["10","20","30"]
int_nums = tuple(map(int,raw_inputs))
print(int_nums)


# 3. filter() (Keep Matching Items)
'''filter() passes each item to a function that returns True or
False, keeping only the items that evaluate to True. Like map(), it returns a lazy iterator.

The filter() function in Python selects items from an iterable that
meet a specific condition (where a testing function returns True) and
discards the rest. Like map(), it returns a lazy filter iterator rather than a list directly.

Syntax: filter(function, iterable)
'''

n = [1,2,2,4,4,3,6,7,88,8,8]
even = list(set(filter(lambda x: x%2 ==0,n)))
print(even) #output: {2, 4, 6, 8, 88}

prfcet_squrs = list(filter(lambda x:math.sqrt(x) % 1==0,squr_numbs))
print(prfcet_squrs)

#Passing None tells Python to filter out anything that evaluates to False.
raw_data = ["Daven", "", None, "Bob", 0, "Mani"]
clean_data = list(filter(None, raw_data))

print(clean_data)


# 4. zip()(Pair Iterables Together)
'''
zip() takes two or more iterables and pairs their elements by
position into tuples. It stops as soon as the shortest iterable runs out.

Syntax: zip(iterable1, iterable2, ...)
'''

names = ["mani","viswa","mahanth","sriram"]
marks = [96,92,87,98]
score_dict = dict(zip(names,marks))
print(score_dict)
#Unzipping with the * unpacking operator:


words = ["banana", "pie", "washington", "book"]
sorts = sorted(words,key=lambda w:len(w))
print(sorts)

nums = [-3, -1, 0, 2, 4, 5]
pos_nums = filter(lambda x: x > 0, nums)
modify_nums = list(map(lambda x: x * 10, pos_nums))
print(modify_nums)

items = ["pen", "notebook", "eraser"]
prices = [1.5, 4.0, 0.75]
item_prices = zip(items,prices)
for item, price in zip(items, prices):
    print(f"{item}: ${price}")

#enumerate()
'''
enumerate() is a built-in Python function that adds a counter to an iterable (such as a list, tuple, or string)
 and returns an enumerate object. When looped over, it yields (index, value) pairs so you can track both the position and the item at the same time.
 syntax:
    enumerate(iterable, start=0)
iterable: Any sequence or collection you can loop through (e.g., a list, string, or dictionary).
start (optional): The number the counter begins at. Defaults to 0.
'''
fruits = ["apple", "banana", "cherry"]

for index, fruit in enumerate(fruits):
    print(index, fruit)

#Pass a value to start when you want human-readable numbering (such as starting at 1):