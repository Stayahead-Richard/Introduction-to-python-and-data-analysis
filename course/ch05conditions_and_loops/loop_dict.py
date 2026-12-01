cities = {
    "London": 9,
    "Cairo": 17,
    "Shanghai": 22,
    "Los Angeles": 5,
    "Shanghai": 23
}
print(cities)

print("Keys")
for key in cities:
    print(key)

print("\nValues")
for value in cities.values():
    print(value)

print("\nKey-value pairs")
for item in cities.items():
    print(item)

print("\nKey-value pairs")
for key in cities:
    print(key, cities[key])