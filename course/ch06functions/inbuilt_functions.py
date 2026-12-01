# These functions are defined in the main module (called __main__)
# print() and input() are the commonly used
#name = input("Enter your name: ")
#print("Hello", name)

# len, min, max, and sum give us statistics when used on a container
nums = [3, 2, 4, 5, 1]

print("Length", len(nums))
print("Smallest", min(nums))
print("Largest", max(nums))
print("Sum", sum(nums))
print("Average", sum(nums) / len(nums))

# sorting
nums = sorted(nums, reverse=True)
print(nums)
students = ["Jane", "Suleiman", "David", "Ali", "Stuart", "Hannah", "Fatima", "Tom"]
# alphabetical order
students = sorted(students)
print(students)
# length order
students = sorted(students, key=len)
print(students)
