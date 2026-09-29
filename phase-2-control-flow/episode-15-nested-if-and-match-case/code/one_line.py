hour = 23
status = "open" if hour < 24 else "closed"
print("Café is", status)

qty = 1
print(f"{qty} cup" + ("s" if qty > 1 else ""))
