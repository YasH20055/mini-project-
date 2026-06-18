# write even from 1 to 20 using list compresion
# even_numbers = [x for x in range(1, 21) if x % 2 == 0]
# print(even_numbers)
 

# generate a list of strings with their lengthfrom another string
# text = "hello world python"
# result = [(word, len(word)) for word in text.split()]
# print(result)


# create a list of lowercase
# import string

# lowercase_letters = [ch for ch in string.ascii_lowercase]
# print(lowercase_letters)




# wap  atm banking system  in which  find deposit money , withdrawo maoney ,acc balance , updated balancd  using function 
# def deposit(balance, amount):
#     return balance + amount

# def withdraw(balance, amount):
#     return balance - amount if amount <= balance else balance

# def check(balance):
#     return balance

# balance = 0

# while True:
#     choice = int(input("1.Deposit 2.Withdraw 3.Check 4.Exit: "))
#     if choice == 1:
#         amt = int(input("Amount: "))
#         balance = deposit(balance, amt)
#         print("Balance:", balance)
#     elif choice == 2:
#         amt = int(input("Amount: "))
#         balance = withdraw(balance, amt)
#         print("Balance:", balance)
#     elif choice == 3:
#         print("Balance:", check(balance))
#     elif choice == 4:
#         break



# to analyse the result of class of a student have 5 subject  and  have to display total marks percntage grade and pass or fail 


# def total(marks):
#     return sum(marks)

# def percentage(total_marks):
#     return total_marks / 5

# def grade(percent):
#     if percent >= 90:
#         return "A"
#     elif percent >= 75:
#         return "B"
#     elif percent >= 50:
#         return "C"
#     else:
#         return "D"

# def result(percent):
#     return "Pass" if percent >= 40 else "Fail"

# marks = []
# for i in range(5):
#     m = int(input(f"Enter marks of subject {i+1}: "))
#     marks.append(m)

# t = total(marks)
# p = percentage(t)
# g = grade(p)
# r = result(p)

# print("Total Marks:", t)
# print("Percentage:", p)
# print("Grade:", g)
# print("Final Result:", r)


# wap by using function that access the numbeer delayed dates and return the accounrt number delayed days and return the ac tho the  given criteria 0 to 5 days 2 rupees 
#5 ot 10 4 rupess  10 to 15  days 7 rupess and last if morese exceed then more also double the amount for fine

# def fine(account, days):
#     if 0 <= days <= 5:
#         amount = days * 2
#     elif 6 <= days <= 10:
#         amount = days * 4
#     elif 11 <= days <= 15:
#         amount = days * 7
#     else:
#         amount = days * 14
#     return account, days, amount

# acc = input("Enter account number: ")
# d = int(input("Enter delayed days: "))

# a, dd, f = fine(acc, d)

# print("Account Number:", a)
# print("Delayed Days:", dd)
# print("Fine:", f)


#wap to calculate the net salary 1)basic salary 2) TAC 20% 3) direct amount (10%)3) 27 % hra
# def net_salary(basic):
#     tac = basic * 0.20
#     direct = basic * 0.10
#     return basic + tac - direct

# basic = float(input("Enter basic salary: "))
# salary = net_salary(basic)

# print("Net Salary:", salary)

