class MenuItem:
    def __init__(self, name, price, stock=10):
        self.name, self.price, self.stock = name, price, stock

    def sell(self, qty):
        if qty > self.stock:
            raise ValueError(f"only {self.stock} {self.name} left")
        self.stock -= qty
        return self.price * qty

cookie = MenuItem("Cookie", 30, stock=2)
try:
    cookie.sell(5)
except ValueError as e:
    print("Sorry:", e)
