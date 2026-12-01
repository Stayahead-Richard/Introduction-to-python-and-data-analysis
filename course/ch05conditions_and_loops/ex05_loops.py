# 1. What are the two types of loops?
#       for and while

# 2. For what is each type of loop commonly used?
#       for - iterating over container contents
#       while - where the completion of the loop is input dependent


# 3. Produce a script that writes to stdout the numbers 0-20 along with their cubes.
for count in range(0, 21):
    print(count, "cubed is", count ** 3)

# 4. Produce a script that writes to stdout every fifth number in the range 1-100.
for count in range(5, 101, 5):
    print(count)

# or with a while loop
num = 5
while num <= 100:
    print(num)
    num += 5

# 5. Produce a script that writes to stdout every number divisible by 3 in the range 1-30.
count = 1
while count <= 30:
    if count % 3 == 0:
        print(count)
    count += 1

# or with a for loop
for num in range(3,31,3):
    print(num)

# 6. Produce a script that writes to stdout a greeting for everyone in the names list who is also in the students list.
#       see ex05_compare_lists.py

# 7. Produce a script that captures, in a list, an arbitrary number of hobbies entered by the user.
#       see ex05_hobbies.py