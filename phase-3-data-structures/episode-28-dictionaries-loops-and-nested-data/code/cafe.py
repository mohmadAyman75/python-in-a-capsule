MENU = {"latte": 60, "mocha": 65, "cheesecake": 85}
order = {"latte": 2, "cheesecake": 1}

print(f"{'item':<12}{'qty':>4}{'price':>8}")
total = 0
for item, qty in order.items():
    line = MENU[item] * qty
    total += line
    print(f"{item.title():<12}{qty:>4}{line:>8}")
print(f"{'TOTAL':<16}{total:>8}")
