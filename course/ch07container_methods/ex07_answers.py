# 1. Create a list containing the numbers 6, 3, 6, 8, 1, 9, 2, 7, 0, 10, 2 and use list methods to:
nums = [6, 3, 6, 8, 1, 9, 2, 7, 0, 10, 2]
#print(dir(nums))

# determine the index of the number 2
print(nums.index(2))

# determine the frequency of the number 6
print(nums.count(6))

# insert the value 99 after the number 8
nums.insert(nums.index(8) + 1, 99)
print(nums)

# reverse the order of the elements
nums.reverse()
print(nums)

# sort the numbers in the list in reverse order
nums.sort(reverse=True)
print(nums)

# 2. For the list above, use inbuilt functions to determine:
# the biggest number
print(max(nums))

# the smallest number
print(min(nums))

# the sum of all the numbers
print(sum(nums))

# 3. Using the dir and/or help inbuilt functions list and describe two methods of each:
# print(dir(tuple)) # etc.
#print(help(list.reverse))

# 4. Declare a variable assigned the string 'nelson rolihlahla mandela' and then use str methods to:
nelson = "nelson rolihlahla mandela"

# create an upper case version of it
nelson_upper = nelson.upper()
print(nelson_upper)

# create a title case version of it
nelson_title = nelson.title()
print(nelson_title)

# extract the middle name
middle_name = nelson.split(" ")[1]
print(middle_name)

# determine the index of the letter i
print(nelson.index("i"))

# determine the frequency of the letter a
print(nelson.count("a"))

# determine if the string contains 'and'
print("and" in nelson)
