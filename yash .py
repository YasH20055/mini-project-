
import time

for i in range(60):
    print("Counting:", i, end="\r")
    time.sleep(1)



# #add two number 


# # a=int (input("enter a number :"))
# # b = int (input ("enter second number :"))

# # print ("sum= ",a+b  )

# #roll dice 
# import random
# roll = random.randint(1,6)
# print("you rolled  : ", roll)


# #Problem 2: Dice roll

# import random

# roll = random.randint(1, 6)
# print("You rolled:", roll)

# #problem 3 : current time 

# import time
# from datetime import datetime


# now = datetime.now()
# print("Current Date and Time:", now.strftime("%Y-%m-%d %H:%M:%S"))


# #8)wap find the largest num from argument you pass using *args

# def find_largest(*args):
   
#     if not args:
#         return None 
#     return max(args)


# print(find_largest(10, 25, 3, 99, 42))   
# print(find_largest(-5, -2, -10))         

# print(find_largest(22,55,44,88,66,77,558,445,15,42,54,))   


# #7) problem wap that calculate avg of nums pass through *args 

# def avg(*args):
#     if not args :
#         return None
#     return sum(args)/len(args)

# print(avg(10,3,5))
# print(avg(1,2,3,4,5,6,7,8,9))
# print(avg(96,57,50,11,34))



# #6) problem : using ** employe details 


# def employee_details(**kwargs):
#     print("Employee Details:")
#     for key, value in kwargs.items():
#         print(f"{key} : {value}")


# employee_details(
#     name="John Doe",
#     age=28,
#     department="Finance",
#     salary=55000,
#     employee_id="EMP102"
# )

# employee_details(
#     name = "yash",
#     age = 2 ,
#     department = "ai" ,
#     salary = 10000 ,
#     emp_id= "yt 46"
# )


# #5) Example: Square of a Number with Lambda


# square = lambda x: x * x

# print(square(5))   
# print(square(10))  


# #4) lambda function to convert a list of strings into uppercase.


# names = ["alice", "bob", "charlie"]


# upper_names = list(map(lambda x: x.upper(), names))

# print(upper_names)

# #3)_example:with two lists and a lambda function to add corresponding elements together.



# list1 = [1, 2, 3, 4]
# list2 = [10, 20, 30, 40]


# result = list(map(lambda x, y: x + y, list1, list2))

# print(result)



# #2)Example: Add 10 to Each Element

# numbers = [1, 2, 3, 4, 5]


# result = list(map(lambda x: x + 10, numbers))

# print(result)

# #1) even num by filter  a lambda function to extract only the even numbers from a list.

# numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]


# even_numbers = list(filter(lambda x: x % 2 == 0, numbers))

# print(even_numbers)


# #9)a lambda function to select only those students who scored 75 or above.


# students = [65, 70, 75, 80, 90, 55, 100]

# passed_students = list(filter(lambda x: x >= 75, students))

# print(passed_students)


# #10)Example: Filter Primes from a List


# def is_prime(n):
#     if n < 2:
#         return False
#     for i in range(2, int(n**0.5) + 1):
#         if n % i == 0:
#             return False
#     return True

# numbers = [2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 13, 15, 17]


# prime_numbers = list(filter(is_prime, numbers))

# print(prime_numbers)

# #11) lambda function to square all the elements in a list.

# numbers = [1, 2, 3, 4, 5]


# squares = list(map(lambda x: x ** 2, numbers))

# print(squares)



# numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]


# even_numbers = filter(lambda x: x % 2 == 0, numbers)


# squares = list(map(lambda x: x ** 2, even_numbers))

# print(squares)


