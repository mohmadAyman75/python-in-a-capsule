MENU = {"espresso": 45, "latte": 60, "mocha": 65, "cheesecake": 85}

item = input("What would you like? ").strip().lower()
if item in MENU:
    qty = int(input("How many? "))
    print(f"{qty} x {item.title()} = {MENU[item] * qty} EGP")
else:
    print("Sorry! We have:", ", ".join(MENU))
