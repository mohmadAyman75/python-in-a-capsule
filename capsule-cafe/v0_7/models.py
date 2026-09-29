"""Capsule Café v0.7 — the classes."""


class MenuItem:
    def __init__(self, name, price, stock=20):
        self.name = name
        self.price = price
        self.stock = stock

    def sell(self, qty):
        if qty > self.stock:
            raise ValueError(f"only {self.stock} {self.name} left")
        self.stock -= qty
        return self.price * qty

    def __str__(self):
        return f"{self.name:<11}{self.price:>4} EGP"


class Drink(MenuItem):
    EXTRA = {"S": 0, "M": 10, "L": 20}

    def price_for(self, size):
        return self.price + Drink.EXTRA[size]


class Customer:
    def __init__(self, name):
        self.name = name
        self.points = 0

    def add_points(self, amount):
        self.points += amount // 10          # 1 point per 10 EGP

    def discount(self):
        return 10 if self.points >= 50 else 0


class Order:
    def __init__(self, customer):
        self.customer = customer
        self.lines = []                      # (name, qty, cost)

    def add(self, item, qty=1):
        self.lines.append((item.name, qty, item.sell(qty)))

    def subtotal(self):
        return sum([cost for _, _, cost in self.lines])

    def total(self):
        return self.subtotal() * (100 - self.customer.discount()) / 100

    def __len__(self):
        return sum([qty for _, qty, _ in self.lines])

    def __str__(self):
        rows = [f"  {n:<12}x{q:<3}{c:>8}" for n, q, c in self.lines]
        return "\n".join([f"Order for {self.customer.name}"] + rows +
                         [f"  {'TOTAL':<16}{self.total():>8.2f}"])
