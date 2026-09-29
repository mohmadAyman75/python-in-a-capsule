class MenuItem:
    def __init__(self, name, price):
        self.name, self.price = name, price
    def describe(self):
        return f"{self.name}: {self.price} EGP"

class Dessert(MenuItem):
    def __init__(self, name, price, vegan=False):
        super().__init__(name, price)
        self.vegan = vegan
    def describe(self):
        text = super().describe()
        return text + (" (vegan)" if self.vegan else "")

print(Dessert("Brownie", 55, vegan=True).describe())
print(MenuItem("Tea", 25).describe())
