class MenuItem:
    def __init__(self, name, price):
        self.name = name
        self.price = price               # goes through the setter below

    @property
    def price(self):
        return self._price

    @price.setter
    def price(self, value):
        if value <= 0:
            raise ValueError("price must be positive")
        self._price = value

latte = MenuItem("Latte", 60)
latte.price = 65
print(latte.price)
try:
    latte.price = -10
except ValueError as e:
    print("refused:", e)
