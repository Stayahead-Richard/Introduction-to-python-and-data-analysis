# we can supply variable numbers of arguments using the * operator before the argument name
# it is common to call this argument *args, but this is not required
def subscribe(name, *interests):

    print("Your name is", name)

    if len(interests) > 0:
        print("Your interests include:")

        for interest in interests:
            print("-", interest)
# end of function

subscribe("David")
subscribe("Fred", "walking", "cookery", "UFO spotting")