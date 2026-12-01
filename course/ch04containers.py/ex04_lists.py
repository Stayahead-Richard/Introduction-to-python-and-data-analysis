# 1. Which brackets are used to declare a list?
# []

# 2. Put the sequence of numbers 1, 2, 3, 4, 5, 6, 7, 8, 9, 10 into a list.
num_list = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]

# 3. Print the fifth number.
print(num_list[4])

# 4. Print the first four numbers.
print(num_list[:3])

# 5. Set the last element to 100.
num_list[-1] = 100

# 6. Set the 2nd, 5th, and 7th elements to 22, 55, and 77 respectively, all in one statement.
# This involves specifying multiple variables on the same line
# While this technique is legal, it can be hard to read
# Some orgnanisations have codeing standards that prohibit this
num_list[1], num_list[4], num_list[6] = 22, 55, 77
print(num_list)
