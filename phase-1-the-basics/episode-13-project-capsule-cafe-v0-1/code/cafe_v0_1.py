# Capsule Café v0.1 — cashier program
CAFE = "Capsule Café"
SERVICE_RATE = 12      # example rate (%)
TAX_RATE = 14          # example rate (%)

print("=" * 32)
print(f"{CAFE:^32}")
print("=" * 32)

customer = input("Customer name: ").strip().title()

item1 = input("Item 1: ").strip().title()
price1 = float(input("  price: "))
qty1 = int(input("  qty: "))

item2 = input("Item 2: ").strip().title()
price2 = float(input("  price: "))
qty2 = int(input("  qty: "))

line1 = price1 * qty1
line2 = price2 * qty2
subtotal = line1 + line2
service = subtotal * SERVICE_RATE / 100
tax = subtotal * TAX_RATE / 100
total = subtotal + service + tax

print()
print(f"Receipt for {customer}")
print("-" * 32)
print(f"{item1:<16}x{qty1:<3}{line1:>11.2f}")
print(f"{item2:<16}x{qty2:<3}{line2:>11.2f}")
print("-" * 32)
print(f"{'Subtotal':<20}{subtotal:>12.2f}")
print(f"{'Service 12%':<20}{service:>12.2f}")
print(f"{'Tax 14%':<20}{tax:>12.2f}")
print(f"{'TOTAL (EGP)':<20}{total:>12.2f}")
print("=" * 32)
print(f"{'Thank you!':^32}")
