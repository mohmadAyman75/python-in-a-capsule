class MenuItem:
    def __init__(self, name, price):
        self.name = name
        self.price = price

    def describe(self):
        return f"{self.name}: {self.price} EGP"

latte = MenuItem("Latte", 60)
mocha = MenuItem("Mocha", 65)
print(latte.describe())
print(mocha.price)
