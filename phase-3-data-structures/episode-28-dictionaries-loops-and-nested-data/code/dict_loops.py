menu = {"Latte": 60, "Mocha": 65, "Tea": 25}
for name in menu:
    print(name)
for name, price in menu.items():
    print(f"{name:<6}{price:>4}")
