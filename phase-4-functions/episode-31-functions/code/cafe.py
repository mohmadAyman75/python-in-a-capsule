MENU = {"latte": 60, "mocha": 65, "cheesecake": 85}

def line_total(item, qty):
    return MENU[item] * qty

def apply_discount(amount):
    if amount >= 200:
        return amount * 0.9
    return amount

order = {"latte": 2, "cheesecake": 1}
subtotal = sum([line_total(i, q) for i, q in order.items()])
print("Subtotal:", subtotal)
print("To pay:", apply_discount(subtotal))
