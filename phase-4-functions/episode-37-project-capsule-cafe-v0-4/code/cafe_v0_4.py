MENU = {"espresso": 45, "latte": 60, "mocha": 65,
        "tea": 25, "cheesecake": 85, "cookie": 30}
DISCOUNT_FROM = 200


def show_menu():
    for name, price in MENU.items():
        print(f"  {name.title():<11}{price:>4} EGP")


def ask_qty(prompt="  qty: "):
    qty = input(prompt)
    while not qty.isdigit():
        qty = input("  numbers only: ")
    return int(qty)


def add_item(cart):
    item = input("  item: ").strip().lower()
    if item not in MENU:
        print("  not on the menu")
        return
    cart[item] = cart.get(item, 0) + ask_qty()


def remove_item(cart):
    item = input("  remove: ").strip().lower()
    if cart.pop(item, None) is None:
        print("  not in your cart")


def subtotal(cart):
    return sum([MENU[i] * q for i, q in cart.items()])


def discount_for(amount):
    return 10 if amount >= DISCOUNT_FROM else 0


def print_receipt(cart):
    sub = subtotal(cart)
    disc = discount_for(sub)
    print("  " + "-" * 28)
    for item, qty in cart.items():
        print(f"  {item.title():<12}x{qty:<3}{MENU[item] * qty:>10}")
    print("  " + "-" * 28)
    print(f"  {'Subtotal':<16}{sub:>10}")
    print(f"  {'Discount':<16}{disc:>9}%")
    print(f"  {'TO PAY':<16}{sub * (100 - disc) / 100:>10.2f}")


def main():
    cart = {}
    actions = {"a": add_item, "r": remove_item}
    while True:
        cmd = input("\n[m]enu [a]dd [r]emove [p]ay: ").strip().lower()
        if cmd == "p":
            print_receipt(cart)
            break
        elif cmd == "m":
            show_menu()
        elif cmd in actions:
            actions[cmd](cart)


main()
