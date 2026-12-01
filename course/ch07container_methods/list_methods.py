names = ["David", "Sarah", "Tom", "Jane"]

# append and insert
# not like this
#names[4] = "Fred"
names.append("Fred")
print(names)
names2 = ["Larry", "Debbie"]
names += names2 
print(names)
names.insert(2, "Harry")
print(names)

# removing
names.remove("Tom")
name = names.pop(0)
print("Removing", name)
print(names)

# sorting
names.sort()  # in place sort
print(names)
# sort can take arguments
names.sort(reverse=True)
print(names)
names.sort(key=len)
print(names)