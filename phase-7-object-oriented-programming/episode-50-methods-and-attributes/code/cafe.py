class MenuItem:
    def __init__(self, name, price, stock=10):
        self.name, self.price, self.stock = name, price, stock

    def sell(self, qty):
        if qty > self.stock:
            raise ValueError(f"only {self.stock} left")
        self.stock -= qty
        return self.price * qty


class Order:
    def __init__(self, customer):
        self.customer = customer
        self.lines = []

    def add(self, item, qty=1):
        cost = item.sell(qty)          # the item checks its own stock
        self.lines.append((item.name, qty, cost))

    def total(self):
        return sum([cost for _, _, cost in self.lines])


latte, cookie = MenuItem("Latte", 60), MenuItem("Cookie", 30, stock=1)
order = Order("Sara")
order.add(latte, 2)
try:
    order.add(cookie, 3)
except ValueError as e:
    print("Cookie:", e)
print(order.customer, order.lines, order.total())
print("Latte stock now:", latte.stock)
