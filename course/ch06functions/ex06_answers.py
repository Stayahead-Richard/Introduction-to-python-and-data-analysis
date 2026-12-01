# 1. Produce a module containing function declarations as follows:

# A function that computes and returns the sum of the odd numbers in the given list or tuple.
def sum_of_odd_numbers(container):

    total = 0
    for element in container:
        if element % 2 == 1:
            total += element

    return total

# A function that computes and returns the area of a rectangle given a length and width.
def rectangle_area(length, width):
    return length * width

# A function that computes and returns compound interest given the principal, interest rate, and number of years. 
# The function should assume a rate of 5 percent.
def compound_interest(principal, years, interest_rate=5):
    annual_rate = 1 + (interest_rate / 100)
    return principal * (annual_rate ** years)   # brackets aren't required but help readability