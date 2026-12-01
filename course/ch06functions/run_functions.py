'''
import makes functions and variables from another module available to this code.
Modules fall into 3 categories:
1.  supplied with Python itself - many are in the module "main" which is imported automatically 
2.  created by ourselves as part of our application
3.  created by 3rd party suppliers - these must be installed
To import a function from another file of ours, we use the import statement.
We supply the file name without an extension.
It is common to use an alias for the file or module - fn is the alias in this program
'''
import functions as fn 

fn.greet()

#value = int(input("Enter a number: "))
#result = fn.cube(value)
#print(result)

# output as input
#print(fn.cube(int(input("Enter a number: "))))

print(fn.multiply(2, 3))

print(fn.is_even(17))

print(fn.first_element(["zero", "one", "two"]))

name_dict = {"fname": "Barry", "lname": "McLarry"}
print(fn.full_name(name_dict))

fn.greet_person("Steve", "Smith")
fn.greet_person(last_name="Smith", first_name="Steve")
fn.greet_person()
fn.greet_person(first_name="Fred")
fn.greet_person("Fred")

prime_candidate = int(input("Enter a candidate number: "))

print(f"Is {prime_candidate} a prime number ? {fn.is_prime(prime_candidate)}")