class MenuItem:
    TAX = 14            # class attribute (shared)
    count = 0

    def __init__(self, name, price):
        self.name = name    # instance attribute
        self.price = price
        MenuItem.count += 1

    def price_with_tax(self):
        return self.price * (100 + MenuItem.TAX) / 100

a = MenuItem("Latte", 60)
b = MenuItem("Tea", 25)
print(MenuItem.count, a.price_with_tax())
