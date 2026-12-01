'''
A class contains variables and/or functions.
Function defined within a class are often called methods to distinguish them from inbuilt or standalone functions.
We define a class with the class keyword.
Python can then create objects from our class.
A class is a blueprint for an object. An object is a memory area that links data with functions.
The class is where we define the variables (to hold the data) and the functions (to deal with the data).
Classes are useful because the guarantee that objects of the class will behave in a predictable way.
The class names that we write should follow the PascalCasing convention - ClassName
The class names Python itself consists of are named differently - str, int, float, etc.
When creating a method, we must supply a first argument conventionally named "self"
'''

class Account:
    # variables? holder's name, account number, balance
    # methods? deposit, withdraw
    # we can initialise the variables in our class using a method called __init__
    # this is a "dunder" method: it is prefixed and suffixed by a double underscore
    # the __init__ method runs when we create an object of a class
    def __init__(self, account_number, name, balance=0):
        self.account_number = account_number
        self.name = name
        self.balance = balance

    def deposit(self, amount):
        self.balance += amount

    def withdraw(self, amount):
        if (self.balance >= amount):
            self.balance -= amount    
        else:
            print("Insufficient funds for account holder", self.name)  

    def __str__(self):
        return f"{self.account_number} held by {self.name}, balance {self.balance}"

# end of Account class

# Creating objects of the class
# we must do this explicitly for classes that are not part of the Python language
# this runs the __init__ method
acc1 = Account(1234, "Fred", 500)
acc2 = Account(9876, "Janet")

# using the methods of the class
acc2.deposit(200)
acc1.withdraw(100)
acc1.withdraw(1000)

#print(f"{acc1.account_number} held by {acc1.name}, balance {acc1.balance}")
#print(f"{acc2.account_number} held by {acc2.name}, balance {acc2.balance}")

print(acc1)
print(acc2)

string_bank = str(acc2)
print(string_bank)

# dir displays all the mathods and variables of a class, including the default ones
#print(dir(acc1))
# help displays methods written by us. We can add cocumentation comments.
#print(help(acc1))