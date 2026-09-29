total = 0
item = input("Item price (0 = done): ")
while item != "0":
    total += float(item)
    print(f"  running total: {total:.2f}")
    item = input("Item price (0 = done): ")
print(f"TOTAL: {total:.2f} EGP")
