# Wrong - don't use lists as defaults
def add_item(item, list=[]):
    list.append(item)
    return list
# Right - use None and create new list
def add_item(item, list=None):
    if list is None:
        list = []
    list.append(item)
    return list


def get_min_max(numbers):
    return min(numbers), max(numbers)
# Get both values
minimum, maximum = get_min_max([5, 2, 8, 1, 9])
print(f"Min: {minimum}, Max: {maximum}")  # Min: 1, Max: 9
# Or as a tuple
result = get_min_max([5, 2, 8, 1, 9])
print(result)  # (1, 9)


#Return VS Print in Functions
def get_greeting_print(name):
    print(f"Hello, {name}!")  # Just displays
def get_greeting_return(name):
    return f"Hello, {name}!"  # Gives back value
# Can't use print version's output
message = get_greeting_print("Alice")  # Prints but returns None
print(message)  # None
# Can use return version's output
message = get_greeting_return("Alice")  # Returns the string
print(message.upper())  # HELLO, ALICE!
#Use return when you need to use the result elsewhere. Use print when you just want to display information