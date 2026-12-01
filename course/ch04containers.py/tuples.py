# tuples are defined using parentheses ()
# They can contain multiple elements separated by a comma
# They are immutable - once created they cannot be changed
# They have an index value that starts a 0
fred_details = ("Fred", 27, ["walking", "fishing"], True)
print(fred_details)
print(fred_details[0])
print(fred_details.index("Fred"))

# Slicing
nums = (1, 2, 3, 1, 2, 3, 9, 7, 5)
print(nums)
print(nums[3:7])

# membership testing
print(27 in fred_details)

# This will fail because tuples are immutable
#fred_details[1] = 28