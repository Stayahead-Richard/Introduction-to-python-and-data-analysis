id = 1121
first_name = "Ada"
last_name = "Lovelace"
checked_bags = True 
visited_countries = ["France", "Germany", "Ireland", "India"]
trip = "Dover to Calais"
#trip = {"begin": "Dover", "end": "Calais"}

# printing with string interpolation
# prefix the str with an f
# include the variable data by enclosing the variable name in curly brackets {}
print(f"{first_name}'s travel details:")
print(f"Passenger: {first_name} {last_name}, ID: {id}")
print(f"Checked bags? {checked_bags}")
print(f"Visiting: {visited_countries}")
print(f"Current trip is {trip}")