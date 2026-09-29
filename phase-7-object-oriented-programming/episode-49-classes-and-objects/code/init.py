class MenuItem:
    def __init__(self, name, price):
        self.name = name
        self.price = price

latte = MenuItem("Latte", 60)
print(latte.name, latte.price)
