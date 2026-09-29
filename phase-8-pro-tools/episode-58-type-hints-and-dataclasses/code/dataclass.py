from dataclasses import dataclass

@dataclass
class MenuItem:
    name: str
    price: float
    stock: int = 20

latte = MenuItem("Latte", 60)
print(latte)
print(latte == MenuItem("Latte", 60))
