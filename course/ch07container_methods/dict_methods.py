cities = {
    "London": 9,
    "Shangai": 23,
    "Cairo": 17,
    "Los Angeles": 5
}
print(cities)

# removing - pop requires a key and returns the element
cities.pop("Cairo")
print(cities)
# popItem doesn't take any arguments
cities.popitem()
print(cities)
# an alternative way of removal is the del command
del cities["London"]
print(cities)

# to add, supply a new key
cities["Paris"] = 5
print(cities)