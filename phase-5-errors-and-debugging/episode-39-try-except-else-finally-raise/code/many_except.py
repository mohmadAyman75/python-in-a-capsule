MENU = {"latte": 60}
for item, qty in [("latte", "2"), ("pizza", "1"), ("latte", "x")]:
    try:
        print(MENU[item] * int(qty))
    except KeyError:
        print(f"{item}: not on the menu")
    except ValueError:
        print(f"{qty}: not a number")
