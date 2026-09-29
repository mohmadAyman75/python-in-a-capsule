class MenuItem:
    def __init__(self, name, price, stock=10):
        self.name = name
        self.price = price
        self.stock = stock

    def describe(self):
        return f"{self.name} — {self.price} EGP ({self.stock} left)"

    def sell(self, qty):
        self.stock -= qty
        return self.price * qty

latte = MenuItem("Latte", 60)
print(latte.sell(2))
print(latte.describe())
