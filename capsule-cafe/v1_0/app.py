"""Capsule Café v1.0 — run: python app.py"""
from models import Customer, Drink, Order
from storage import export_report, load_menu, save_orders


def ask_int(prompt: str, low: int = 1, high: int = 20) -> int:
    while True:
        answer = input(prompt)
        if answer.isdigit() and low <= int(answer) <= high:
            return int(answer)
        print(f"  a number {low}-{high}, please")


def take_order(menu, customer: Customer) -> Order:
    order = Order(customer)
    while (name := input("  item (Enter = done): ").strip().lower()):
        item = menu.get(name)
        if item is None:
            print("  not on the menu")
            continue
        size = "M"
        if isinstance(item, Drink):
            size = input("  size S/M/L: ").strip().upper() or "M"
            if size not in Drink.EXTRA:
                size = "M"
        try:
            order.add(item, ask_int("  qty: "), size)
        except ValueError as e:
            print(" ", e)
    return order


def main() -> None:
    menu = load_menu()
    customers: dict[str, Customer] = {}
    orders: list[dict] = []
    while (cmd := input("\n[o]rder [r]eport [q]uit: ").strip().lower()) != "q":
        if cmd == "o":
            name = input("  customer: ").strip().title()
            customer = customers.setdefault(name, Customer(name, points=60))  # demo
            order = take_order(menu, customer)
            if order.lines:
                print(f"  total {order.total():.2f} EGP "
                      f"({customer.discount()}% off)")
                customer.add_points(order.total())
                orders.append(order.to_dict())
                save_orders(orders)
        elif cmd == "r":
            print("  sold:", export_report(orders))


if __name__ == "__main__":
    main()
