cafe = "Capsule Café"
customer = input("Customer: ").strip().title()
item = "Spanish Latte"
price, qty = 72.5, 2
total = price * qty

print(f"{cafe:^28}")
print("-" * 28)
print(f"Customer: {customer}")
print(f"{item:<18}x{qty:>2}")
print(f"{'TOTAL':<18}{total:>8.2f}")
print("-" * 28)
