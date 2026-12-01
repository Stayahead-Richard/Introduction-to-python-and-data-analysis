# 1. Produce a script that prompts the user to enter a number 
# and writes "big number" to stdout if the number is greater than 10.
# 2. Extend the script created previously so that it writes "small number" to stdout 
# if the number is not greater that 10.
num = input("Enter a number: ")
num = int(num)

if num > 10:
    print("Big number")
else:
    print("Small number")

# 3. Produce a script that prompts the user to enter a number and writes to stdout:
#       "Good number" if the number is divisible by 3
#       "Not bad" if the remainder is 1 on division by 3
#       "Bad number" if the remainder is 2 on division by 3
num = int(input("Another number please: "))
remainder = num % 3

if remainder == 0:
    print("Good number")
elif remainder == 1:
    print("Not bad")
else:
    print("Bad number")