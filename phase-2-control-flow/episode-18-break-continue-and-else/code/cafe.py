total = 0
while True:
    entry = input("Price (or 'done'): ").strip().lower()
    if entry == "done":
        break
    if not entry.isdigit():
        print("  numbers only, please")
        continue
    total += int(entry)
print(f"TOTAL: {total} EGP")
