'''
A decorator is a function that takes another function, wraps it with extra behavior (before and/or after it runs),
and returns the new wrapped function—without changing the original function's code. They are commonly used for
logging, timing, caching, and access control.

A decorator defines an inner wrapper function, runs extra code around the original function, and returns wrapper.
'''

from functools import wraps

def uppercase(func):
    @wraps(func)
    def wrapper(*args, **kwargs):
        result = func(*args, **kwargs)
        return result.upper()  # Decorator handles the transformation
    return wrapper

@uppercase
def word(string):
    return string  # Original function just returns the normal string

uppr_word = word("mani")
print(uppr_word)  # Output: MANI


def greater_first(func):
    @wraps(func)
    def wrapper(a,b):
        if a<b:
            a,b = b,a
        return func(a,b)
    return wrapper

@greater_first
def div(a,b):
    return a/b
