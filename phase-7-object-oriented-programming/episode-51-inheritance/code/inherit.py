class MenuItem:
    def __init__(self, name, price):
        self.name = name
        self.price = price

    def describe(self):
        return f"{self.name}: {self.price} EGP"

class Dessert(MenuItem):
    pass

cake = Dessert("Cheesecake", 85)
print(cake.describe())
print(isinstance(cake, MenuItem))
