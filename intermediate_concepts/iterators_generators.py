'''
When you loop over a list of 10 million items, Python has to hold all 10 million
items in RAM at once. Iterators and generators solve this by producing one item at a
time on demand (lazy evaluation), keeping memory usage near zero regardless of dataset size.
'''

'''
1. Iterable vs. Iterator
Iterable: Any object you can loop over (lists, tuples, strings, dicts, sets).
    Under the hood, it implements __iter__().

Iterator: An object that tracks its current position and produces the next value when you call next() on it.
    It implements both __iter__() and __next__().

When you run a for loop, Python calls iter() to get an iterator, then repeatedly calls next()
    until it hits a StopIteration exception
'''

nums = [10,20,30]
it = iter(nums)

print(next(it)) #10
print(next(it)) #20
print(next(it)) #30
# print(next(it)) --error Raises StopIteration (iterator is exhausted)
# Once an iterator is exhausted, it cannot be reset. You have to create a new one.

'''
2. Custom Iterator (Connecting to OOP)
You can build your own iterator class by defining __iter__ and __next__:
'''

class Countdown:
    def __init__(self,start):
        self.current = start

    def __iter__(self):
        return self

    def __next__(self):
        if self.current <= 0:
            raise StopIteration

        value = self.current
        self.current -= 1
        return value

for i in Countdown(5):
    print(i) #prints 5,4,3,2,1

#Writing a full class for this is verbose. That is why Python has generators.


'''
3. Generators (yield)
A generator is a function that uses yield instead of return. When yield is reached,
the function pauses, sends the value back to the caller, and remembers all its local
variables until the next next() call resumes it.


Generators automatically implement __iter__() and __next__(), and they
raise StopIteration automatically when the function finishes.
'''
def countdown_gen(start):
    while start > 0:
        yield start
        start -= 1

gen = countdown_gen(3)
print(next(gen))  # 3
print(next(gen))  # 2
print(next(gen))  # 1

# generator comprehansion
#Just like list comprehensions, you can write one-line generators by replacing square brackets [] with parentheses ()
import sys

# List comprehension: builds and stores all 100,000 numbers in memory
list_comp = [x ** 2 for x in range(100_000)]

# Generator expression: stores only the recipe to compute the next number
gen_expr = (x ** 2 for x in range(100_000))

print(sys.getsizeof(list_comp))  # ~800,984 bytes (varies by platform)
print(sys.getsizeof(gen_expr))   # ~200 bytes

'''
When to Use Generators
Large files or datasets: Reading a 10 GB log file line-by-line without crashing your machine.

Infinite sequences: Generating IDs, Fibonacci numbers, or sensor streams that have no fixed end.

Data pipelines: Chaining multiple transformations together (like filter -> map) without creating intermediate lists.
'''