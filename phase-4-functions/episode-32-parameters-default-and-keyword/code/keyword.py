def order_line(item, qty, price):
    return f"{qty} x {item} = {qty * price}"

print(order_line(price=60, item="Latte", qty=2))
print(order_line("Mocha", price=65, qty=1))
