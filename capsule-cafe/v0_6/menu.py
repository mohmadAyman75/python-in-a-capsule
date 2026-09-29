"""The café menu."""
MENU = {"espresso": 45, "latte": 60, "mocha": 65,
        "tea": 25, "cheesecake": 85, "cookie": 30}


def show_menu():
    for name, price in MENU.items():
        print(f"  {name.title():<11}{price:>4} EGP")
