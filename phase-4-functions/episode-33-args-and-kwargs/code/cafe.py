MENU = {"latte": 60, "mocha": 65, "cheesecake": 85, "cookie": 30}

def order(*items, **options):
    total = sum([MENU[i] for i in items])
    if options.get("large"):
        total += 15 * len(items)
    if "coupon" in options:
        total -= options["coupon"]
    note = options.get("note", "-")
    return total, note

print(order("latte", "cookie"))
print(order("mocha", "latte", large=True, note="no sugar"))
print(order("cheesecake", coupon=20))
