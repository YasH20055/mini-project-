
#problem 1: wap to handle zero division error when is used divided by zero 
# a = int(input("enter a num "))
# b = int(input("enter a num"))
# try:
#     print(a / b)
# except ZeroDivisionError:
#     print("Cannot divide by zero")

# alternate answer for this problem 

# a = int ( input("enter a number : "))
# b = int ( input("enter a number:"))
 
# if b == 0:
#     print("divide by zero is not valid ")
# else:
#     c = a/b 
#     print("result is :" ,c)

#problem: wap that excepts an intger from user and handles error if the num is invalid

# a = int(input("enter first number: "))
# b = int (input("enter second number: "))

# try:
#     print(a /b)
# except ZeroDivisionError:
#     print("invalid number ")
    
# numbers = [1, 2, 3, 4, 5, 6]

# a = int(input("Enter index: "))

# if 0 <= a < len(numbers):
#     print( numbers[a])
# else:
#     print("Invalid index, out of range")

# make function that handle multiple exception like index error , zerodivisionerror , value error by using saperate except block that multiple error

# def handle_exceptions():
#     numbers = [10, 20, 30, 40, 50]

#     try:
#         idx = int(input("Enter index: "))
#         divisor = int(input("Enter divisor: "))
#         result = numbers[idx] / divisor
#         print("Result:", result)

#     except IndexError:
#         print("Error: Index out of range")
#     except ZeroDivisionError:
#         print("Error: Cannot divide by zero")
#     except ValueError:
#         print("Error: Please enter valid numbers only")


# handle_exceptions()

# using finally black while performing division 

# a = int(input("enter a num "))
# b = int(input("enter a num"))
# try:
#     print(a / b)
# except ZeroDivisionError:
#     print("Cannot divide by zero")
# finally:
#     print("program is excuted successfully ")

# Correct way to open and read a text file


# file = open(r"C:\Users\cgc\Desktop\data .csv", "r")

# print(file.read())


# file.close()

# file = open (r"C:\Users\cgc\Downloads\annual-enterprise-survey-2024-financial-year-provisional-size-bands.csv", "r")


# print(file.read() )

# file.close()



