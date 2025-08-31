def add(firstName,lastName):
    firstName = firstName.capitalize()
    return firstName + " " + lastName


fname = "manu"
lname = "Dai"


name = add(fname, lname)
print(name)  # Output: John Doe