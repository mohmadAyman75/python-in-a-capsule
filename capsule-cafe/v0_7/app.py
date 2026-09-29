from models import MenuItem, Drink, Customer, Order

MENU = {
    "latte": Drink("Latte", 60),
    "mocha": Drink("Mocha", 65),
    "cheesecake": MenuItem("Cheesecake", 85, stock=3),
}

sara = Customer("Sara")
sara.points = 55                      # a loyal customer

order = Order(sara)
order.add(MENU["latte"], 2)
order.add(MENU["cheesecake"], 1)
try:
    order.add(MENU["cheesecake"], 5)
except ValueError as e:
    print("!", e)

print(order)
print("items:", len(order), "| discount:", sara.discount(), "%")
sara.add_points(int(order.total()))
print("points now:", sara.points)
