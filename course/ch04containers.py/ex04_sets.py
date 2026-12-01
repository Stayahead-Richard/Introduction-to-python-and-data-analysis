# 1. What is the difference between a set and a list?
# sets don't allow duplicate values and are unordered

# 2. Which brackets are used to declare a set?
# {}

# 3. How does one create an empty set?
empty_set = set()
print(type(empty_set))

# 4. How does one distinguish between a literal set and a literal dict?
# a literal dict has name:value pairs, a literal set has value1, value2, etc.

# 5. Put the sequence of numbers 1, 1, 2, 2, 3, 3, 4, 4, 5, 5 into a set.
num_set = {1, 1, 2, 2, 3, 3, 4, 4, 5, 5}
print(num_set)

# 6. What is the size of the set?
print(len(num_set))

