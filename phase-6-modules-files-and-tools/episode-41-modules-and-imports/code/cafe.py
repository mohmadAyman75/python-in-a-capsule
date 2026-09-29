from menu import MENU, price_of
from pricing import with_tax

order = {"latte": 2, "cookie": 1}
subtotal = sum([price_of(i) * q for i, q in order.items()])
print("Items:", ", ".join(order))
print("With tax:", with_tax(subtotal))
