# 2. Produce a script that imports the module you created in step 1 and tests each of the functions therein.
import ex06_answers as an

input_list = [1,2,3,4,5,6]
result = an.sum_of_odd_numbers(input_list)
print("Sum of odd numbers", result)

width = 10
length = 20
print(f"Area of a rectangle with a width of {width} and a length of {length} is {an.rectangle_area(length, width)}")

principal = int(input("How much do you want to invest? "))
years = int(input("For how many years? "))

total = an.compound_interest(principal, years)
total = round(total, 2)
print(f"Compound interest on £{principal} for {years} years at 5% yields £{total}")

total = an.compound_interest(principal, years, 6)
total = round(total, 2)
print(f"Compound interest on £{principal} for {years} years at 6% yields £{total}")