print("1) Espresso  2) Latte  3) Cheesecake")
choice = input("Choice: ").strip()

match choice:
    case "1": item, price = "Espresso", 45
    case "2": item, price = "Latte", 60
    case "3": item, price = "Cheesecake", 85
    case _: item, price = None, 0

if item is None:
    print("Please choose 1, 2 or 3")
else:
    if item != "Cheesecake":
        size = input("Size S/L: ").strip().upper()
        if size == "L":
            price += 15
    print(f"{item}: {price} EGP")
