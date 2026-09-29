class MenuItem:
    def __init__(self, name, price):
        self.name, self.price = name, price

    def __str__(self):                      # for users
        return f"{self.name} ({self.price} EGP)"

    def __repr__(self):                     # for developers
        return f"MenuItem({self.name!r}, {self.price})"

latte = MenuItem("Latte", 60)
print(latte)
print([latte])
