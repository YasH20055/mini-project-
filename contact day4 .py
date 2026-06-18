contact = {
    "raj": 42324,
    "suraj": 2205043,
    "mangal": 585265244,
    "raghu": 9657501134
}

name = input("Enter the name to access: ")
ac = contact.get(name)   

if ac is not None:
    print(f"{name}'s contact number is {ac}")
else:
    print("Name not found in contacts")
