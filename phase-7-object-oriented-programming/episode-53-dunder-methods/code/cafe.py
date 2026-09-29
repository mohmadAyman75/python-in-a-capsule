class MenuItem:
    def __init__(self, name, price):
        self.name, self.price = name, price
    def __str__(self):
        return f"{self.name:<11}{self.price:>4}"


class Order:
    def __init__(self, customer):
        self.customer = customer
        self.items = []
    def add(self, item, qty=1):
        self.items += [item] * qty
        return self
    def __len__(self):
        return len(self.items)
    def total(self):
        return sum([i.price for i in self.items])
    def __str__(self):
        lines = [str(i) for i in self.items]
        return "\n".join([f"Order for {self.customer}:"] + lines
                         + [f"{'TOTAL':<11}{self.total():>4}"])


latte, cake = MenuItem("Latte", 60), MenuItem("Cheesecake", 85)
order = Order("Sara").add(latte, 2).add(cake)
print(order)
print("items:", len(order))
