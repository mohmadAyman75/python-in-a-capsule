MENU = {"espresso": 45, "latte": 60, "mocha": 65,
        "tea": 25, "cheesecake": 85}

by_price = sorted(MENU.items(), key=lambda kv: kv[1])
names = [name for name, _ in by_price]
print("Cheapest first:", names)

best_value = min(MENU, key=MENU.get)
print("Best value:", best_value)

under_60 = list(filter(lambda n: MENU[n] < 60, MENU))
print("Under 60:", under_60)
