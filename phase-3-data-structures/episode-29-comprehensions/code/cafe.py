MENU = {"espresso": 45, "latte": 60, "mocha": 65, "cheesecake": 85, "tea": 25}

under_50 = [name for name, price in MENU.items() if price < 50]
happy_hour = {name: price * 80 // 100 for name, price in MENU.items()}

print("Budget picks:", under_50)
for name, price in happy_hour.items():
    print(f"{name.title():<11}{MENU[name]:>4} → {price:>3}")
