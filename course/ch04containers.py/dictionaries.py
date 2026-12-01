book = {
    "title": "It",
    "author": "Stephen King",
    "published": 1990
} 
# subscripts [] use the key rather than a number
print(book["author"])

# Adding or changing the elements 
book["published"] = 1991
print(book)
# If it can't find the key, Python adds a key value pair
book["price"] = 10.0
print(book)

# Membership testing
print("title" in book)
# Python doesn't test for values, use the value() method
print("It" in book.values())