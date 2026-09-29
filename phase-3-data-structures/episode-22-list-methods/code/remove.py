cart = ["Latte", "Tea", "Mocha", "Tea"]
cart.remove("Tea")        # first "Tea" only
print(cart)
last = cart.pop()         # removes + returns the last
print(last, cart)
del cart[0]
print(cart)
