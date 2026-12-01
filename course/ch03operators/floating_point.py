# Floating point arithmetic can be unreliable
# Some decimal numbers cannot be exactly represented in binary, for example 0.1
print(0.1 * 3)
# There is a standard designed to solve the for operating systems
# It's not quite accurate, so we should avoid using float for money values and other very sesitive numbers
# Libraries such NumPy have functions to avoid these problems
print(1/3)

# binary numbers can be represented in Python by prefixing the literal with 0b
binary_num = 0b101
print(binary_num)
# We can represent hexadecimal numbers too
hex_num = 0xc
print(hex_num)