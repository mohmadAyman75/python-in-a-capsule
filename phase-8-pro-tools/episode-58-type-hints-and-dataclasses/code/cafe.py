from dataclasses import dataclass, field


@dataclass
class MenuItem:
    name: str
    price: int


@dataclass
class Order:
    customer: str
    lines: list[tuple[MenuItem, int]] = field(default_factory=list)

    def add(self, item: MenuItem, qty: int = 1) -> "Order":
        self.lines.append((item, qty))
        return self

    def total(self) -> int:
        return sum(item.price * qty for item, qty in self.lines)


latte, cake = MenuItem("Latte", 60), MenuItem("Cheesecake", 85)
order = Order("Sara").add(latte, 2).add(cake)
print(order.total())
print(order.lines[0])
