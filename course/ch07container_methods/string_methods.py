s1 = "Hello world"
s2 = "Hello world"

print(s1, type(s1), id(s1))
print(s2, type(s2), id(s2))
# the id's are identical because s1 and s2 point to the same object
# Python chaeck to see if the string exists in memory before creating a new one
# It does this for all immutable objects

greeting = "what's your name?"
print(greeting)
print(greeting.capitalize())
print(greeting.title())
print(greeting.upper())
print(greeting.lower())
print(greeting.split(" ")[1])
print(greeting.split("'"))
print(greeting.index(" ")) # index value of the first space
print(greeting.index(" ", 7)) # index value of the second space
print(greeting.endswith("?"))

# print a unicode character - registered trademark symbol
# \u indicate unicode, \n is a new line, \t is a tab, \\ is a backslash
print("\u00ae")

# print out multiple lines
print("Hello\nWorld")
print("""Hello
        World""")

# chaining methods
file_name = "    My Photos                      "
# we want to convert the file name to snake_case and remove the trailing blanks
#stripped_name = file_name.strip()
#lower_name = stripped_name.lower()
#snake_case_name = lower_name.replace(" ", "_")
#print(snake_case_name)

# we can do the same thing by chaining methods
print(file_name.strip().lower().replace(" ", "_"))

# formatting output
people = [("David", 30), ("Sarah", 21), ("Tom", 9)]
for person, age in people:
    print(f"{person:9} |{age:3}")

# parsing a number with basic exception handling
# exception handling allows your program to stop cleanly rather than crash
num = input("Enter a floating point number to parse: ")
try:
    num = float(num)
    print(num * 2)
except:
    print("Invalid number")
