MENU = {"latte": 60, "mocha": 65, "cheesecake": 85}

def bill(order, service=12, tax=14, discount=0):
    """Return the total to pay for an order dict {item: qty}."""
    subtotal = sum([MENU[i] * q for i, q in order.items()])
    total = subtotal * (100 + service + tax - discount) / 100
    return round(total, 2)

order = {"latte": 2, "cheesecake": 1}
print(bill(order))
print(bill(order, discount=10))
print(bill(order, service=0))
