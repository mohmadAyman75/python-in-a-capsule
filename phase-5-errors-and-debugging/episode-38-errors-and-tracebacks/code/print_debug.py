prices = ["60", "45", "85"]
total = 0
for p in prices:
    print("DEBUG:", type(p), p)
    total += int(p)
print(total)
