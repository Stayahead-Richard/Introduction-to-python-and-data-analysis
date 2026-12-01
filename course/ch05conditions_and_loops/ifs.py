# multi line comment follows
'''
The basic if can have a number of formats
The basic syntax is if-test followed by a block of code
if also supports 2 value logic (if-else)
and multi value logic (if-elif...optional else)
Only the first matching branch is ever executed
'''

num = -7

# code blocks must be indented to the same level
if num == 5:
    print("num is 5")
    print("num is still 5")
elif num < 5:
    print("num is less than 5")
else:
    print("num is greater than 5")
# end of of statement

# Ternary expressions are a shortcut to initialise a variable to one of two values
# Python doesn't support ternary expressions, but they can be simulated
hour = 6

action = "Get up" if hour >= 7 else "Go back to sleep"

print(action)