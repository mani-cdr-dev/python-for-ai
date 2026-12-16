'''
Exceptions are runtime errors (like dividing by zero, accessing a missing dictionary key,
or opening a file that doesn't exist). Without exception handling, a single unexpected error
crashes your entire program. Proper exception handling lets you catch errors gracefully, recover when possible, and clean up resources.
'''

#Put risky code inside try, and handle specific errors in except.
try:
    num = int(input("Enter a number: "))
    result = 10 / num
except ValueError:
    print("That is not a valid integer.")
except ZeroDivisionError:
    print("You cannot divide by zero.")

#You can also catch multiple exception types in one block using a tuple, and capture the error message with as e
try:
    result = 10 / int("abc")
except (ValueError, ZeroDivisionError) as e:
    print(f"Input error: {e}")

'''
The Full Structure: else and finally
Python gives you two optional clauses that make error handling much cleaner:

else: Runs only if the try block succeeded with no exceptions. Keeps your try block small so you don't accidentally catch unrelated errors.

finally: Runs no matter what—whether an error occurred, was caught, or wasn't caught. Used for cleanup (closing files, database connections, or network sockets).
'''

def divide(a,b):
    try:
        result = a/b
    except ZeroDivisionError:
        print("You Cannot Divide by zero\n")
        return None
    else:
        print("Division Successful")
        return result
    finally:
        print("Exception Block Finish!")

print(divide(2,8))


# Raising Exceptions (raise)
'''
Sometimes you want to trigger an exception yourself when invalid data
enters your function, rather than letting bad data silently corrupt your program
'''

def set_age(age):
    if age<0:
        raise ValueError("Age cannot be negitive")
    return age

set_age(-5)  # Raises ValueError: Age cannot be negative.

#Custom Exceptions (Connecting to OOP)
# For larger projects, you can create your own domain-specific
# exceptions by inheriting from Python's built-in Exception class:

class InsufficientFunds(Exception):
    pass

def withdrawl(balance,amount):
    if amount > balance:
        raise InsufficientFunds(f"Balance is {balance}, but you are trying to withdraw {amount}.Pls check the Funds!")
    return balance - amount

try :
    bal = int(input("Enter the balance in the account: "))
    amt = int(input("Enter the amount to be withdraw: "))
    withdrawl(bal,amt)
except InsufficientFunds as e:
    print(f"Transition failed: {e}")
else:
    print(f"{amt} Withdraw successfull!")
finally:
    print("The Transaction Completed Successfully!")


def get_item(lst,idx):
    try:
        return lst[idx]
    except IndexError:
        return "Index Out of range"

def parse_int(text):
    try:
        convo_text = int(text)
    except (ValueError, TypeError):
        print("Invalid number")
        return None
    else:
        print("Parsed successfully")
        return convo_text
    finally:
        print("Done")

print(parse_int("abc"))


class WeakPasswordError(Exception):
    pass
def validate_password(pwd):
    if len(pwd) < 8:
        raise WeakPasswordError("Password must be at least 8 characters.")
    return True

# Caller handles the exception
try:
    validate_password("12345")
except WeakPasswordError as e:
    print(f"Error: {e}")
