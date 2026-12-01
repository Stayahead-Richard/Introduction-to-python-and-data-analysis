'''
Loops (or iterative statements) come in two varieties: the while loop and the for loop.
Both types can be used in all circumstances, but one will often be more appropriate.
While loops are common when receiving input (IO), reading files and other situations 
where then end of the process is not obvious.
The for is easier to write because the control commands follow the "for" keyword. 
They after used when dealing with containers or when we know the number of iterations in advance.
'''
print("while loop")
count = 1

while count <= 5:
    print(count)
    count += 1
# end of loop

print("\nfor loop with the range() function")
for value in range(1,6):
    print(value)

names = ["David", "Sarah", "Tom", "Jane"]

print("\nIterating over a list with a while loop")
index = 0
while index < len(names):
    print(names[index])
    index += 1

print("\nIterating over a list with a for loop")
for name in names:
    print(name)

print("\nDealing with the names in reverse order requires a while loop")
index = len(names) - 1
while index >= 0:
    print(names[index])
    index -= 1

# continue breaks out of the current iteration of the loop
print("\nI don't like the number 3")
for value in range(1,6):
    if value == 3 or value == 4:
        continue
    print(value)

# break exits the loop entirely
print("\nBreak exits this loop")
while True: # an infinite, we must use break to get out of it
    value = input("Entter a whole number from 1 to 10: ")
    value = int(value)
    if value >=1 and value <= 10:
        print("You entered", value)
        break 
    # end if
# end of loop