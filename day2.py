a=int(input("enter first number :"))
b=int(input("enter second number :"))
c=int(input("enter third number :"))
if a > b and a > c:
    print(f"{a} is greater than {b} and {c}")
elif b > a and b > c:
    print(f"{b} is greater than {a} and {c}")
elif c > a and c > b :
    print(f"{c} is greater than {a} and {b}")
else:
    print("Two or more numbers are equal and largest.")



   