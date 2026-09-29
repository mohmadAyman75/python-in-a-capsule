MENU = {"espresso": 45, "latte": 60, "mocha": 65,
        "tea": 25, "cheesecake": 85, "cookie": 30}


def ask_int(prompt, low=1, high=20):
    while True:
        try:
            value = int(input(prompt))
        except ValueError:
            print("  numbers only")
            continue
        if low <= value <= high:
            return value
        print(f"  choose {low}-{high}")


def add_item(cart):
    item = input("  item: ").strip().lower()
    if item not in MENU:
        print("  not on the menu:", ", ".join(MENU))
        return
    cart[item] = cart.get(item, 0) + ask_int("  qty: ")


def total(cart):
    return sum([MENU[i] * q for i, q in cart.items()])


def main():
    cart = {}
    while True:
        cmd = input("\n[a]dd [p]ay [q]uit: ").strip().lower()
        try:
            if cmd == "a":
                add_item(cart)
            elif cmd == "p":
                print(f"  total: {total(cart)} EGP")
                break
            elif cmd == "q":
                break
            else:
                print("  unknown command")
        except Exception as e:           # last safety net
            print("  something went wrong:", e)


main()
