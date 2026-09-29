class MenuItem:
    def __init__(self, name, price):
        self.name = name
        self.price = price

class Drink(MenuItem):
    SIZES = {"S": 0, "M": 10, "L": 20}

    def __init__(self, name, price, size="M"):
        super().__init__(name, price)      # let the parent do its part
        self.size = size

    def final_price(self):
        return self.price + Drink.SIZES[self.size]

latte = Drink("Latte", 60, "L")
print(latte.name, latte.size, latte.final_price())
