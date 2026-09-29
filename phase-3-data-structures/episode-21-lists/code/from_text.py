line = input("Prices (with spaces): ")
prices = line.split()
print(prices)
total = 0
for p in prices:
    total += float(p)
print("Total:", total)
