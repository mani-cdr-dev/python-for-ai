''' List Comprehensions:'''
# These are a concise way to create lists in Python. They allow you to generate a new list by applying an expression to each item in an existing iterable (like a list or range) and optionally filtering items based on a condition.

# Traditional approach
'''
squares = []

for i in range(1, 6):
    squares.append(i ** 2)

print(squares)
'''

# Using Comphresion
#Syntax: [expression for item in iterable]
squares = [n**2 for n in range(1,6)]
print(squares)

#List Comprehension with conditions :
# [expression for item in iterable if condition]
numbers = [1,2,3,4,5]
even_numbs = [n for n in numbers if n%2 == 0]
print(even_numbs)

'''
Adding an if-else transformation (if-else at the front):
Transforms every item based on a condition. Notice the position shift—if-else goes before the for keyword.
'''
labels = [f"even: {x}" if x % 2 ==0 else "odd" for x in numbers]
print(labels)

#nested comprehansion
matrix = [[1,2],
          [3,4],
          [5,6]
        ]
numbs = [num for row in matrix for num in row]
# Output: [1, 2, 3, 4, 5, 6]

'''Set Comprehensions'''
#Almost identical to list comprehensions, but they create sets.
#Sets automatically remove duplicate elements.
itms = [1,2,3,4,4,5,5,5]
unique_itms = {n for n in itms}
print(unique_itms)

'''Dictionary Comprehensions'''
# Creating a dictionary from a list
names = ["Mani","Viswa","Dhushyanth"]
name_dict = {name:len(name) for name in names}
print(name_dict)

# Filtering and transforming an existing dictionary
prices = {"apple": 1.2, "banana": 0.5, "cherry": 3.0}
discounted = {k: round(v * 0.9, 2) for k, v in prices.items() if v > 1.0}
# Output: {'apple': 1.08, 'cherry': 2.7}
'''
Normal for loop way
discounted = {}
for k, v in prices.items():
    if v > 1.0:
        discounted[k] = round(v * 0.9, 2)
'''
#{key: (value_if_true if condition else value_if_false) for key, value in iterable}