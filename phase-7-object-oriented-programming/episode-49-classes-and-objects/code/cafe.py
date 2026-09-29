class MenuItem:
    def __init__(self, name, price, stock=10):
        self.name = name
        self.price = price
        self.stock = stock

MENU = {
    "latte": MenuItem("Latte", 60),
    "mocha": MenuItem("Mocha", 65, stock=3),
    "cookie": MenuItem("Cookie", 30, stock=0),
}
for key, item in MENU.items():
    status = "sold out" if item.stock == 0 else f"{item.stock} left"
    print(f"{item.name:<8}{item.price:>4} EGP  ({status})")
