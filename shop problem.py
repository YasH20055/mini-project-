shop = []
items = ["charger","cable","led","notebook","pen"]

stock = [
    int(input("Enter remaining stock for charger: ")),
    int(input("Enter remaining stock for cable: ")),
    int(input("Enter remaining stock for led: ")),
    int(input("Enter remaining stock for notebook: ")),
    int(input("Enter remaining stock for pen: "))
]

status = [
    "need of new items" if stock[0] <= 4 else "no need new item",
    "need of new items" if stock[1] <= 4 else "no need new item",
    "need of new items" if stock[2] <= 4 else "no need new item",
    "need of new items" if stock[3] <= 4 else "no need new item",
    "need of new items" if stock[4] <= 4 else "no need new item"
]

print(status)
