print("=== Capsule Café — cashier ===")
item = input("Item: ")
price = float(input("Price: "))
qty = int(input("Quantity: "))

total = price * qty
print("-----------------------------")
print(qty, "x", item, "=", total, "EGP")
