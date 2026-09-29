def line_total(price: float, qty: int) -> float:
    return price * qty

name: str = "Latte"
prices: list[int] = [60, 45]
menu: dict[str, int] = {"latte": 60}
discount: int | None = None

print(line_total(60, 2))
