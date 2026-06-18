# m=[
# [1,2],
# [3,4]
# ]
  
# print(m)
# n=[
#     [5,5],
#     [4,4]
# ]
# print(n)
# b =[[c for c in range(3)]for r in range (3)]
# print(b)
#** squre of even number in range 1 to 100
# for i in range(1, 101):   
#     if i % 2 == 0:        
#         print(i, "=", i*i)


# to find the word>5 in dict
# j = {
#     "world": ["rajaram", "suraj", "ramandeep", "baba ramdev", "gurukul", "sitaram"]
# }


# g = [word for word in j["world"] if len(word) > 5]

# print("Words longer than 5 letters:", g)

#student db that stores roll name marks ******

# students = [
#     {"name": "rahul",   "roll": 1, "marks": 10},
#     {"name": "raj",     "roll": 2, "marks": 52},
#     {"name": "raghu",   "roll": 3, "marks": 42},
#     {"name": "surya",   "roll": 4, "marks": 51},
#     {"name": "rohit",   "roll": 5, "marks": 42},
#     {"name": "keda",    "roll": 6, "marks": 58},
#     {"name": "suman",   "roll": 7, "marks": 57},
#     {"name": "saurabh", "roll": 8, "marks": 42}
# ]


# for s in students:
#     print(s)
#adding subject and try to calculate the topper of the class 
# students = [
#     {"name": "rahul",   "roll": 1, "marks": {"english": 40, "marathi": 35, "hindi": 45}},
#     {"name": "raj",     "roll": 2, "marks": {"english": 60, "marathi": 55, "hindi": 70}},
#     {"name": "raghu",   "roll": 3, "marks": {"english": 30, "marathi": 40, "hindi": 35}},
#     {"name": "surya",   "roll": 4, "marks": {"english": 50, "marathi": 60, "hindi": 55}},
#     {"name": "rohit",   "roll": 5, "marks": {"english": 45, "marathi": 42, "hindi": 48}},
#     {"name": "keda",    "roll": 6, "marks": {"english": 70, "marathi": 65, "hindi": 75}},
#     {"name": "suman",   "roll": 7, "marks": {"english": 55, "marathi": 52, "hindi": 58}},
#     {"name": "saurabh", "roll": 8, "marks": {"english": 40, "marathi": 45, "hindi": 42}}
# ]
# for student in "marks" :
#     if marks[english].sum()>40:
#         print("pass")
#     else:
#         print("fail")



# patiant = [
#     { "name": "ramu", "id": 202, "age":58, "seeking":"covid 19"},
#     { "name": "dhananjay", "id": 421, "age":55, "seeking":"maleria"},
#     { "name": "gajani", "id": 78, "age":81, "seeking":"heart problem"},
#     { "name": "sachin", "id": 58, "age":65, "seeking":"dengue"},
#     { "name": "hemant", "id": 652, "age":70, "seeking":"breathing problem"},
#     { "name": "neha", "id": 121, "age":38, "seeking":"eye problem"},
# ]

# for p in patiant:  
#     if p["age"] > 60:
#          print("name of the person:", p["name"], "\nage of the person:", p["age"],"\nid of the person:",p["id"],"\npatiant problem:",p["seeking"])


#word counter & analyzer - takes a paragraph  as input counts words finds longest words count vowels using string methods and loops 


# wap to store student anme and kmarks that store grade according to the a b c d display the grade of student 

students = [
    {"name": "rahul",   "roll": 1, "marks": {"english": 40, "marathi": 35, "hindi": 45}},
    {"name": "raj",     "roll": 2, "marks": {"english": 60, "marathi": 55, "hindi": 70}},
    {"name": "raghu",   "roll": 3, "marks": {"english": 30, "marathi": 40, "hindi": 35}},
    {"name": "surya",   "roll": 4, "marks": {"english": 50, "marathi": 60, "hindi": 55}},
    {"name": "rohit",   "roll": 5, "marks": {"english": 45, "marathi": 42, "hindi": 48}},
    {"name": "keda",    "roll": 6, "marks": {"english": 70, "marathi": 65, "hindi": 75}},
    {"name": "suman",   "roll": 7, "marks": {"english": 55, "marathi": 52, "hindi": 58}},
    {"name": "saurabh", "roll": 8, "marks": {"english": 40, "marathi": 45, "hindi": 42}}
]
# def get_grade(avg):
#     if avg >= 90:
#         return "A"
#     elif avg >= 80:
#         return "B"
#     elif avg >= 70:
#         return "C"
#     elif avg >= 60:
#         return "D"
#     else:
#         return "Fail"
# for s in students:
#     marks = s["marks"]
#     avg = sum(marks.values()) / len(marks)
#     grade = get_grade(avg)
#     print(s["name"], "=>", grade)

temperature = [
    {"city": "nashik", "temp": 10},
    {"city": "yesgaon", "temp": 2},
    {"city": "malegaon", "temp": 40},
    {"city": "himachal", "temp": 50},
    {"city": "unna", "temp": 65},
    {"city": "cgc", "temp": 200}
]

for i in temperature:
    if i["temp"] > 35:
        print(i["city"], "-", i["temp"], " this is not acceptable")





