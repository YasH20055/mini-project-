a = int(input("enter a number:"))

if a in range(2, 5) or (a > 20 and a % 2 == 0):
    print("not weird")
elif a in range(6, 20):
    print("weird")
else:
    print("weird")

   