orders = [
    {"customer": "Sara", "item": "Latte", "qty": 2},
    {"customer": "Omar", "item": "Tea", "qty": 1},
]
for o in orders:
    print(f"{o['customer']} ordered {o['qty']} x {o['item']}")
