MENU = {
    "espresso": 45, "latte": 60, "mocha": 65,
    "tea": 25, "cheesecake": 85, "cookie": 30,
}
cart = {}                     # item -> qty

while True:
    cmd = input("\n[m]enu [a]dd [r]emove [c]art [p]ay: ").strip().lower()

    if cmd == "m":
        for name, price in MENU.items():
            print(f"  {name.title():<11}{price:>4} EGP")

    elif cmd == "a":
        item = input("  item: ").strip().lower()
        if item not in MENU:
            print("  not on the menu")
            continue
        qty = input("  qty: ")
        if not qty.isdigit():
            print("  numbers only")
            continue
        cart[item] = cart.get(item, 0) + int(qty)

    elif cmd == "r":
        item = input("  remove: ").strip().lower()
        if cart.pop(item, None) is None:
            print("  not in your cart")

    elif cmd == "c":
        for item, qty in cart.items():
            print(f"  {qty} x {item.title()}")

    elif cmd == "p":
        lines = [(i, q, MENU[i] * q) for i, q in cart.items()]
        subtotal = sum([t for _, _, t in lines])
        discount = 10 if subtotal >= 200 else 0
        pay = subtotal * (100 - discount) / 100
        print("  " + "-" * 28)
        for item, qty, total in lines:
            print(f"  {item.title():<12}x{qty:<3}{total:>10}")
        print("  " + "-" * 28)
        print(f"  {'Subtotal':<16}{subtotal:>10}")
        print(f"  {'Discount':<16}{discount:>9}%")
        print(f"  {'TO PAY':<16}{pay:>10.2f}")
        break
