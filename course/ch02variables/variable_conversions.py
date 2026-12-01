first = "Hello"
second = "world"
print(first, second)

# str is a class and classes have functions built into them
# functions defined inside a class are often called "methods"
print(first.upper(), second.upper())

num = 1 # num is an int
num = "one" # it's OK to change the variable's type
#print(num + 2) # this won't work because num is now a string

num2 = num 
print(num2)

# num, num2, first and second are reference variables - they point to (reference) and object in memory
# id() gives us the memory address of the object the variable points to
print(id(first))
print(id(second))
print(id(num))
print(id(num2))
# num and num2 point towards the same object, so we see the same memory address

# many languages support constants - variables that can't be changed
# Python does not support constants
# there is a convention  that if we don't want a value changes, we write its name in SCREAMING_SNAKE_CASE 
MAX_DELEGATES = 12

num3 = 5
print(float(num3))

# print() automatically does this num3 is + " " + str(num3)
print("num3 is", num3) 

# Everything can be converted into a bool. Everything in Python is True or False
# these are True
print(bool(2))
print(bool("Hello"))
print(bool([1,2,3]))

# these are the only False values
print("\nFalse values") # here \n in a str means a new line character
print(bool(0))
print(bool(-0.0)) # -1 is true, as is any negative number
print(bool(""))
print(bool([]))
print(bool({}))
print(bool(None))
print(False)