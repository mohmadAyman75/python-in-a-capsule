def order_line(item, qty, price):
    return f"{qty} x {item} = {qty * price}"

print(order_line("Latte", 2, 60))
print(order_line(2, "Latte", 60))
