MENU = {"latte": 60, "mocha": 65}      # global constant: read-only

def add_to_cart(cart, item, qty=1):
    cart[item] = cart.get(item, 0) + qty
    return cart

def cart_total(cart):
    return sum([MENU[i] * q for i, q in cart.items()])

cart = {}
add_to_cart(cart, "latte", 2)
add_to_cart(cart, "mocha")
print(cart, cart_total(cart))
