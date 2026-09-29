class MenuItem:
    def __init__(self, name, price, stock=0):
        self.name = name
        self.price = price
        self.stock = stock

latte = MenuItem("Latte", 60, stock=12)
latte.stock -= 2
latte.price = 62
print(latte.name, latte.price, latte.stock)
