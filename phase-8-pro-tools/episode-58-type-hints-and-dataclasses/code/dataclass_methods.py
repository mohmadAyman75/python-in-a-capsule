from dataclasses import dataclass, field

@dataclass
class Order:
    customer: str
    items: list[str] = field(default_factory=list)

    def add(self, item: str) -> None:
        self.items.append(item)

o = Order("Sara")
o.add("Latte")
print(o)
