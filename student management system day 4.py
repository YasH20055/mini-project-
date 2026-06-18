# Student Management System using dict

students = {
    "abhi":   {"roll": 1, "mail": "abhi@1.com",   "marks": 42},
    "ram":    {"roll": 2, "mail": "ram@2.com",    "marks": 50},
    "shyam":  {"roll": 3, "mail": "shyam@3.com",  "marks": 45},
    "suraj":  {"roll": 4, "mail": "suraj@4.com",  "marks": 84},
    "darshan":{"roll": 5, "mail": "darshan@5.com","marks": 58},
    "raghu":  {"roll": 8, "mail": "raghu@8.com",  "marks": 95},
    "ratan":  {"roll": 9, "mail": "ratan@9.com",  "marks": 65},
    "sanjay": {"roll": 10,"mail": "sanjay@10.com","marks": 75}
}


# name = input("Enter new student name: ")
# students[name] = {
#     "roll": int(input("Enter roll: ")),
#     "mail": input("Enter email: "),
#     "marks": int(input("Enter marks: "))
# }
# print("Added:", students[name])


# name = input("Enter student name to update: ")
# if name in students:
#     students[name]["roll"] = int(input("New roll: "))
#     students[name]["mail"] = input("New email: ")
#     students[name]["marks"] = int(input("New marks: "))
#     print("Updated:", students[name])
# else:
#     print("Not found!")


# name = input("Enter student name to search: ")
# print(students.get(name, "Not found!"))

t= "" 
tm = 0


for name,detail in students.items():
    if detail["marks"] > tm:
        tm = detail["marks"]
        t= name
print(t, "is the topper with", tm, "marks")

