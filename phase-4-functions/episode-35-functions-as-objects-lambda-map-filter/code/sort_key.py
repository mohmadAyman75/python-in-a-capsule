menu = [("Latte", 60), ("Tea", 25), ("Cheesecake", 85)]

def by_price(item):
    return item[1]

print(sorted(menu, key=by_price))
print(sorted(menu, key=by_price, reverse=True)[0])
