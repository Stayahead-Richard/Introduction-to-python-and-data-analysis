# this text is commented out because it follows a # symbol 

# statements are terminated by the newline character

# Python is case sensitive and keywords are lower case

# this is a variable - a named area of memory
# it is declared (given a name) and initialised (given a starting value) in the same statement
# the naming convention for variables, functions and scripts is snake_case
current_temp = 22

current_temp = 21 # it's called a variable because its value can change

# print the valiable value preceeded by a string label. Python's print functiona adds a space between arguments
print("Temperature is", current_temp, "is it hot?")

# I want to add a comma before the last message
# I can do this by building a string and storing it in a variable
string_var = "Temperature is " + str(current_temp) + ", is it hot?"
print(string_var)

# indenting is required in Python code blocks
if current_temp > 30:
    # this is a code block which will be executed if the condition above is true
    # the lines of code here must be indented to the same level
    print("Yes, it's hot")
else:
    print("No, it's not hot")

print("Finished")

# line 23 and 27 are sometimes called "headers"
# lines 24-26 and 28 are sometimes called a "suite"
# lines 23-28 are a compound statement
