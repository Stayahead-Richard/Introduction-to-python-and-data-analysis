# sets don't hold duplicate values
# They use {} like dictionaries, but don't have name:value pairs
# They us a series of comma separated values 
# They are not indexed
# set support merge commands (covered later)
# This creates an empty set 
empty_set = set()

nums = {1, 2, 3, 2, 2, 2, 8, 5, 8, 1, 2, 3, 4}
print(type(nums))
# no duplicates were added
print(nums)

# the number of elements in the set
print(len(nums))

# membership testing
print(2 in nums)
