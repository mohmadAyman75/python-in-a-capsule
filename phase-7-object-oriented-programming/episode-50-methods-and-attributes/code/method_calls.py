class Order:
    def __init__(self, customer):
        self.customer = customer
        self.lines = []            # (name, price, qty)

    def add(self, name, price, qty=1):
        self.lines.append((name, price, qty))

    def subtotal(self):
        return sum([p * q for _, p, q in self.lines])

    def total(self):
        sub = self.subtotal()
        return sub * 0.9 if sub >= 200 else sub

o = Order("Sara")
o.add("Latte", 60, 2)
o.add("Cheesecake", 85)
print(o.subtotal(), o.total())
