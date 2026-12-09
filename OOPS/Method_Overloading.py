'''
In languages like Java or C++, you can write multiple methods with the same name as long as their parameter lists differ.
In Python, if you define add(a, b) and then add(a, b, c), Python simply forgets the first definition
'''

'''
To achieve the same flexibility, Python uses three approaches:
1. Default Arguments & *args (Most Common):
Write one flexible method that handles varying numbers of inputs.
2. @functools.singledispatch (Type-Based Overloading):
 Lets you run completely different functions depending on the data type of the first argument.
'''

from functools import singledispatch

# Approach 1: Using *args for variable arguments
class Calculator:
    def add(self, *numbs):
        return sum(numbs)

calc = Calculator()
print(calc.add(23,21))
print(calc.add(14,4,12,7))

# Approach 2: Type-based overloading with @singledispatch
@singledispatch
def process(data):
    return f"Default Processing: {data}"

@process.register(int)
def _(data):
    return f"Processing Integer: {data * 2}"

@process.register(list)
def _(data):
    return f"Processing Lists: {data} of len {len(data)}"

process(23)
process([14,32,12,45,67])