# An operator is a symbol that affects on or more operands
# Operands are variables, literals or a mixture of both
# Expressions are statements that yield a new value

# In the expression below, = is the assignment operator
# It copies what's on its right hand side to its left hand side
num = 9

# num and 4 are operands
# * is the multiplication operator
# = is the assignment operator
result = num * 4
print(result)

# Operator categories
# 1.    arithmetic      numeric results
#                       + add
#                       - subtract
#                       * multiply
#                       / divide
#                       % modulus (remainder)
#                       ** power of 
#                       // floor division
# 2.    relational      boolean results
#                       >, >=, ==, <, <=, is, in
# 3.    logical         one operand or the other
#                       and, or
# 4.    assigment       assign values to other variables
#                       =, -=, +=, *=, /=, **=

# 1.    arithmetic
#       division
print(9 / 4) # these 2 ints are promoted to floats

#       floor division
print(9 // 2)

#       modulus (remainder)
print(9 % 4)

#       exponent
print(2 ** 3)

# 2.    remainder
num1 = 7
num2 = 7

# equality of value
print(num1 == num2)

# equality of reference
print(num1 is num2)

nums1 = [7]
nums2 = [7]

print(nums1 == nums2)
print(nums1 is nums2)

# membership test
print("e" in "Hello")

# for dicts, Python assumes we are testing keys rather than values
coords = {"x": 8, "y": 10}
print(8 in coords)
print("y" in coords)

# 3.    logical
# the logical "and" returns True if all conditions are true
print(num1 > 5 and num1 < 7)

# the logical "or" returns True if any condition is true
print(num1 > 5 or num1 < 7)

# 4.    assignment
count = 0
count = count + 1
count += 1          # does exactly the same as the line above
print(count)