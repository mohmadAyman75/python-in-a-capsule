latte, cheesecake = 60, 85
subtotal = latte * 2 + cheesecake
service = subtotal * 12 / 100   # example
tax = subtotal * 14 / 100       # example
total = subtotal + service + tax

print("-" * 26)
print("Subtotal:", subtotal)
print("Service 12%:", round(service, 2))
print("Tax 14%:", round(tax, 2))
print("TOTAL:", round(total, 2), "EGP")
print("-" * 26)
