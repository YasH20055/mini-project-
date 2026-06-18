
#  wap to desicion smart calsulatro with the help of arithmatic module ,add,sub, mul, div,power,fact,root


# import math

# def smart_calculator():
#     print("Smart Calculator")
#     print("Choose operation:")
#     print("1. Add")
#     print("2. Subtract")
#     print("3. Multiply")
#     print("4. Divide")
#     print("5. Power")
#     print("6. Factorial")
#     print("7. Square Root")

#     choice = int(input("Enter choice (1-7): "))

#     if choice in [1, 2, 3, 4, 5]:
#         num1 = float(input("Enter first number: "))
#         num2 = float(input("Enter second number: "))

#         if choice == 1:
#             print("Result:", num1 + num2)
#         elif choice == 2:
#             print("Result:", num1 - num2)
#         elif choice == 3:
#             print("Result:", num1 * num2)
#         elif choice == 4:
#             if num2 != 0:
#                 print("Result:", num1 / num2)
#             else:
#                 print("Error: Division by zero!")
#         elif choice == 5:
#             print("Result:", math.pow(num1, num2))

#     elif choice == 6:
#         num = int(input("Enter a number: "))
#         print("Result:", math.factorial(num))

#     elif choice == 7:
#         num = float(input("Enter a number: "))
#         if num >= 0:
#             print("Result:", math.sqrt(num))
#         else:
#             print("Error: Cannot take square root of negative number!")

#     else:
#         print("Invalid choice!")

# # Run the calculator
# smart_calculator()



# to design dice scrolling simulation ganarate no from 1 to 6 



# import random

# def dice_roll():
#     print(" Dice Rolling Simulation ")
#     while True:
#         roll = random.randint(1, 6)  
#         print("You rolled:", roll)

#         choice = input("Roll again? (y/n): ").lower()
#         if choice != 'y':
#             print("Thanks for playing!")
#             break


# dice_roll()


#wap using date and time module design a digital clock 


# import time
# from datetime import datetime

# def digital_clock():
#     while True:
        
#         now = datetime.now()
#         current_time = now.strftime("%H:%M:%S")  

        
#         print(" Current Time:", current_time, end="\r")  

        
#         time.sleep(1)


# digital_clock()


#****only counting 

# import time

# for i in range(5):
#     print("Counting:", i, end="\r")
#     time.sleep(1)


# wap using date and time module design  age exact yr ,month , date , time 

# from datetime import datetime

# def calculate_age():
   
#     birth_date_str = input("Enter your birth date and time (YYYY-MM-DD HH:MM:SS): ")
    
    
#     birth_date = datetime.strptime(birth_date_str, "%Y-%m-%d %H:%M:%S")
    
    
#     now = datetime.now()
    
   
#     age_delta = now - birth_date
    
   
#     total_seconds = age_delta.total_seconds()
    
   
#     years = age_delta.days // 365
#     months = (age_delta.days % 365) // 30
#     days = (age_delta.days % 365) % 30
#     hours = int((total_seconds // 3600) % 24)
#     minutes = int((total_seconds // 60) % 60)
#     seconds = int(total_seconds % 60)
    
#     print("\nYour Exact Age is:")
#     print(f"{years} Years, {months} Months, {days} Days, {hours} Hours, {minutes} Minutes, {seconds} Seconds")


# calculate_age()


