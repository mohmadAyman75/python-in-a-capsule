class Order:
    def __init__(self, lines=None):
        self.lines = lines or []          # (name, price)
    def __len__(self):
        return len(self.lines)
    def __add__(self, other):             # merge two orders
        return Order(self.lines + other.lines)
    def __str__(self):
        return f"Order with {len(self)} item(s)"

sara = Order([("Latte", 60)])
omar = Order([("Tea", 25), ("Cookie", 30)])
table = sara + omar
print(len(sara), len(omar))
print(table)
