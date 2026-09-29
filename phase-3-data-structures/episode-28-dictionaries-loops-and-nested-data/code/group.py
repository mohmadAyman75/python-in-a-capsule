orders = [("Sara", "Latte"), ("Omar", "Tea"), ("Sara", "Cake")]
by_customer = {}
for name, item in orders:
    if name not in by_customer:
        by_customer[name] = []
    by_customer[name].append(item)
print(by_customer)
