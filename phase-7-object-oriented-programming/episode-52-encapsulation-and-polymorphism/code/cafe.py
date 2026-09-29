class MenuItem:
    def __init__(self, name, price):
        self.name = name
        self._price = price

    @property
    def price(self):
        return self._price

    def label(self):
        return f"{self.name} — {self.price} EGP"


class Drink(MenuItem):
    def label(self):
        return "[drink] " + super().label()


class Dessert(MenuItem):
    def label(self):
        return "[dessert] " + super().label()


menu = [Drink("Latte", 60), Dessert("Cheesecake", 85), Drink("Tea", 25)]
for item in menu:
    print(item.label())
