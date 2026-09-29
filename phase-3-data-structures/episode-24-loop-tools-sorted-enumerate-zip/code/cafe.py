items = ["Espresso", "Latte", "Mocha", "Cheesecake"]
prices = [45, 60, 65, 85]
sold = [12, 30, 8, 15]

print("== Today's report ==")
for n, (item, p, s) in enumerate(zip(items, prices, sold), start=1):
    print(f"{n}. {item:<11}{s:>3} x {p:>3} = {s * p:>5}")

income = []
for p, s in zip(prices, sold):
    income.append(p * s)
print(f"Total income: {sum(income)} EGP")
best = max(zip(sold, items))
print(f"Best seller: {best[1]} ({best[0]} sold)")
