class MenuItem:
    def __init__(self, name, price):
        self.name, self.price = name, price
    def __eq__(self, other):
        return self.name == other.name
    def __lt__(self, other):
        return self.price < other.price
    def __repr__(self):
        return self.name

a, b = MenuItem("Latte", 60), MenuItem("Latte", 62)
print(a == b)
print(sorted([MenuItem("Cake", 85), MenuItem("Tea", 25), a]))
