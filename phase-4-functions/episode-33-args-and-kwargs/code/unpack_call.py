def line(item, qty, price):
    return f"{qty} x {item} = {qty * price}"

data = ("Latte", 2, 60)
print(line(*data))

info = {"item": "Tea", "qty": 3, "price": 25}
print(line(**info))
