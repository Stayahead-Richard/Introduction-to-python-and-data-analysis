# 1. Create a dictionary comprising the following data.
traveller = {
    "id": 1121,
    "first_name": "Ada",
    "last_name": "Lovelace",
    "checked_bags": True,
    "visited_countries": ["France", "Germany", "Ireland", "India"],
    "trip": "Dover to Calais"
}
print(traveller)

# 2. Get the last name from the dictionary and print it.
print(f"Last name: {traveller['last_name']}")

# 3. Set the checked bags value in the dictionary to False.
traveller["checked_bags"] = False
print(traveller)

# 4. Ada has visited the UK. Add a key value pair to the dictionary to reflect this.
#traveller["visited_uk"] = True 
#print(traveller)
# OR
traveller["visited_countries"].append("UK")
print(traveller)