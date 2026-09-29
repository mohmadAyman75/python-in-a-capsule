"""Capsule Café v1.0 — domain classes."""
from dataclasses import dataclass, field
from datetime import datetime


@dataclass
class MenuItem:
    name: str
    price: int
    stock: int = 99

    def unit_price(self, size: str = "M") -> int:
        return self.price

    def sell(self, qty: int) -> None:
        if qty > self.stock:
            raise ValueError(f"only {self.stock} {self.name} left")
        self.stock -= qty


@dataclass
class Drink(MenuItem):
    EXTRA = {"S": 0, "M": 10, "L": 20}

    def unit_price(self, size: str = "M") -> int:
        return self.price + Drink.EXTRA[size]


@dataclass
class Customer:
    name: str
    points: int = 0

    def discount(self) -> int:
        return 10 if self.points >= 50 else 0

    def add_points(self, amount: float) -> None:
        self.points += int(amount) // 10


@dataclass
class Order:
    customer: Customer
    lines: list = field(default_factory=list)      # (name, size, qty, cost)
    time: str = field(default_factory=lambda: datetime.now().strftime("%H:%M"))

    def add(self, item: MenuItem, qty: int = 1, size: str = "M") -> None:
        item.sell(qty)
        self.lines.append((item.name, size, qty, item.unit_price(size) * qty))

    def subtotal(self) -> int:
        return sum(cost for *_, cost in self.lines)

    def total(self) -> float:
        return self.subtotal() * (100 - self.customer.discount()) / 100

    def to_dict(self) -> dict:
        return {"customer": self.customer.name, "time": self.time,
                "lines": self.lines, "total": self.total()}
