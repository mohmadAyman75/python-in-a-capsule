order_code = input("Order code: ")   # LAT-2026-0042

item_code = order_code[:3]
year = order_code[4:8]
number = order_code[-4:]

print("Item:", item_code)
print("Year:", year)
print("Order number:", int(number))
