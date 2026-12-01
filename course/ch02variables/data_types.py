# Every variable has a type
# There are 8 fundamental types

# Scalar types hold one value

# 1.    bool
# Can be True or False - these are keywords, not strings like "True" or "False"
invoice_paid = False 
print("Type:", type(invoice_paid), "value:", invoice_paid)

if invoice_paid:
    print("Please ignore this message")
else:
    print("You have 7 days to pay up")

# 2.    int
# a integer (whole) number
num_delegates = 5
print("Type:", type(num_delegates), "value:", num_delegates)

num_delegates = num_delegates + 1 
print(num_delegates)

# 3.    float
# a number with a decimal point
song_duration = 3.45 # 3.45 mins
print("Type:", type(song_duration), "value:", song_duration)

song_duration = song_duration + 1 # the literal number 1 is "promoted" to 1.0 
print(song_duration)

song_duration = 4
song_duration = song_duration + 0.75 # the variable get promoted here
print(song_duration)

# 4.    None
# a built in value for empty variables
empty = None 
print("Type:", type(empty), "value:", empty)

# 5.    complex
# these have a real part and a imaginary part (like the square root of -1)
comp = 2 + 4j
print("Type:", type(comp), "value:", comp)

# Container types can hold multiple values

# 6.    list
# multiple values with an index number that starts at 0
# can be changed 
# delineated by []
delegates = ["Fred", "Janet", "Helga", "Steve"]
print("Type:", type(delegates), "value:", delegates)

# 7.    dict
# multiple key-value pairs
# each value has a key
# can be changed
# delineated by {}
book = {
    "title": "It",
    "author": "Stephen King",
    "published": 1990
} 
print("Type:", type(book), "value:", book)

# 8.    str
# can be delineated by single or double quotes
name = "Raymond"
name2 = "Geraldine"
print("Type:", type(name), "value:", name)

# str, list and dict are subscriptable, meaning we can use an index to find a value
print(name[1])
print(delegates[1])
# dict requires us to supply a key rather than an int
print(book["title"])