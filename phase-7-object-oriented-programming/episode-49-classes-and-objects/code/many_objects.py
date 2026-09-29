class MenuItem:
    def __init__(self, name, price):
        self.name = name
        self.price = price

menu = [MenuItem("Latte", 60), MenuItem("Mocha", 65), MenuItem("Cookie", 30)]
for item in menu:
    print(f"{item.name:<8}{item.price:>4}")
cheapest = min(menu, key=lambda i: i.price)
print("cheapest:", cheapest.name)
