items = ["Latte", "Mocha", "Tea"]
prices = [60, 65, 25]
for item, price in zip(items, prices):
    print(f"{item:<8}{price:>4} EGP")
