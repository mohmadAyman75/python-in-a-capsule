item = input("Drink: ").strip().lower()
size = input("Size (S/L): ").strip().upper()

if item == "latte":
    if size == "L":
        price = 75
    else:
        price = 60
else:
    price = 45
print(f"{item.title()} ({size}): {price} EGP")
