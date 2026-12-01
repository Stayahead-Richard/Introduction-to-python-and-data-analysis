# Lists are defined using square brackets
# They are populated using comma separated values
names = ["David", "sarah", "tom", "Jane"]
# It is possible to mix and match different types in a list
#names = ["David", "sarah", "tom", "Jane", 3, 27.4]
# This is inadvisable because it makes processing the more complicated and potentially more error-prone
print(names)

# We can use the index to identify elements if the list
# Indexes start at 0
print(names[1])
names[1] = "Sarah"
names[2] = "Tom"
print(names)
# Index elements can be negative. A -1 identifies the last element
print(names[-1])
print(names[-2])

# Slicing allows more flexible access to a list - we can access a range of values
nums = [0,1,2,3,4,5,6,7,8,9]
# Slicing uses a colon to define begin and end positions
# The begin position is inclusive, the end condition is exclusive
print(nums[3:7])
# These arguments have defaults. 
# From zero up to 2, the start defaults to zero
print(nums[:3]) 
# The end defaults to the end of the list
print(nums[5:])
# A third argument defines a "step", meaning the interval. This defaults to 1
print(nums[2::2])

# The length of a list
print(len(names))

# Deleting from a list
del names[1:3]
print(names)

# Membership testing
print("David" in names)
print("David" not in names)