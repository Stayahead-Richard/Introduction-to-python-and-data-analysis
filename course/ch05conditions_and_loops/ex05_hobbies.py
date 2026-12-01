print("Enter a hobby. Type q when finished")

hobbies = []
hobby = input("Hobby: ")

while hobby != "Q" and hobby != "q":
    hobbies.append(hobby)
    hobby = input("Another hobby: ")

print(hobbies)