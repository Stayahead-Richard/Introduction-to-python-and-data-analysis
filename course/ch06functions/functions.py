'''
Functions are units of code.
They allow us to call the code by name.
This increases code reuse and code readability.
A function may simply run a block of code.
A function may take arguments.
A function may return a value.
A function may both take an argument and return a value.
The syntax to create a function is def name(argument1, argument2,...)
'''

# a function with no arguments of return value
def greet():
    print("Hello")
    print("How are you?")

# a function with an argument and a return
# the keyword return ends processing in a function
def cube(num):
    return num ** 3

# multiply 2 numbers and return the product
# this rquires 2 comma-separated arguments
def multiply(num1, num2):
    return num1 * num2

# return True if a number is evern, False if it's odd
def is_even(num):
    return num % 2 == 0

# return the first element in a list
def first_element(list):
    return list[0]

# return the full name from keys in a dict
def full_name(dict):
    return dict["fname"] + " " + dict["lname"]

# greeting with 2 arguments
# the arguments have default values (empty strings)
def greet_person(first_name="", last_name=""):
    print("Hello", first_name, last_name)

def is_prime(candidate):
    count = 2
    while count < candidate:
        if candidate % count == 0:
            return False 
        count += 1
    # if we get to the end it must be a prime number
    return True