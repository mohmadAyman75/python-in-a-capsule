class Drink:
    def __init__(self, name):
        self.name = name
    def prepare(self):
        return f"brewing {self.name}"

class Dessert:
    def __init__(self, name):
        self.name = name
    def prepare(self):
        return f"slicing {self.name}"

class Snack:
    def __init__(self, name):
        self.name = name
    def prepare(self):
        return f"warming {self.name}"

for item in [Drink("Latte"), Dessert("Cheesecake"), Snack("Croissant")]:
    print(item.prepare())
