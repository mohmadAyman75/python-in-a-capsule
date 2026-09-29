from datetime import datetime

from menu import MENU, show_menu
from storage import load_orders, save_orders, export_report


def ask_int(prompt, low=1, high=20):
    while True:
        try:
            value = int(input(prompt))
            if low <= value <= high:
                return value
        except ValueError:
            pass
        print(f"  a number {low}-{high}, please")


def take_order():
    cart = {}
    while True:
        item = input("  item (or 'done'): ").strip().lower()
        if item == "done":
            return cart
        if item in MENU:
            cart[item] = cart.get(item, 0) + ask_int("  qty: ")
        else:
            print("  not on the menu")


def main():
    orders = load_orders()
    print(f"Capsule Café — {len(orders)} saved order(s)")
    while True:
        cmd = input("\n[m]enu [o]rder [r]eport [q]uit: ").strip().lower()
        if cmd == "m":
            show_menu()
        elif cmd == "o":
            cart = take_order()
            if cart:
                total = sum([MENU[i] * q for i, q in cart.items()])
                orders.append({"time": datetime.now().strftime("%H:%M"),
                               "cart": cart, "total": total})
                save_orders(orders)
                print(f"  saved — total {total} EGP")
        elif cmd == "r":
            counts = export_report(orders)
            print("  report.csv:", counts)
        elif cmd == "q":
            break


if __name__ == "__main__":
    main()
