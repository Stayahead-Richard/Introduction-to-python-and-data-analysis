nums = {1, 2, 3, 2, 2, 2, 3, 4, 8, 5, 1}
print(nums)

# sets are mutable so we can add or remove elements
nums.add(5)
nums.add(7)
print(nums)

# we can multiple element by using the (poorly named) update method
nums.update([6, 11, 23, 11])
print(nums)

# removing
#nums.remove(99) # errors if the element is not there
nums.discard(99) # no message if the element is not there
nums.discard(5)
nums.pop()
nums.pop()
print(nums)

# nums is now a tuple
nums = (1, 2, 3, 2, 2, 2, 3, 4, 8, 5, 1)
# count element occurrence
print(f"The number 2 appears {nums.count(2)} times")
