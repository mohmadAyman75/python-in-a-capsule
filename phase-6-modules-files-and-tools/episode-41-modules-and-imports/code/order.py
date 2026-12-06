"""Capsule Café - order.py: take the order, item by item."""   # NEW 41
from cafe_menu import menu, make_cart          # NEW 41


def add_items(order, *items):                  # *items = any number of items
    """Add every item to the order list."""
    for item in items:
        order.append(item)
    print(f"  + {', '.join(items)}")


def undo(order):
    """Take out the last item."""
    if order:
        print(f"  - 1 {order.pop()}")


def show_cart(order):
    """Print the cart so far."""
    for item, count in make_cart(order).items():
        print(f"  {count} x {item}")


commands = {"undo": undo, "cart": show_cart}   # a dict of functions


def take_order():
    """Ask for items until done. Return the order list."""
    order = []
    print("Add:", ", ".join(menu), "- or: 2 latte, cart, undo, done")
    while True:
        item = input("Add: ").strip().lower()
        if item == "done":
            break
        if item in commands:                   # undo or cart
            commands[item](order)
            continue
        how_many = 1                           # "2 latte" -> 2 lattes
        parts = item.split()
        if len(parts) == 2 and parts[0].isdigit():
            how_many, item = int(parts[0]), parts[1]
        if not 1 <= how_many <= 20:            # 99 lattes? no
            print("  From 1 to 20, please")
            continue
        if item not in menu:
            print("  Not on the menu! We have:", ", ".join(menu))
            continue
        add_items(order, *([item] * how_many))
    return order
