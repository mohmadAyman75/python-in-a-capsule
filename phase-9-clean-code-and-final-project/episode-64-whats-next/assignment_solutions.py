"""Python in a Capsule - Assignment 9: CLEAN CODE & FINAL PROJECT
Solutions for the 10 mini projects.
Run the file and choose a project number."""

import json
from dataclasses import dataclass

# ============================================================
# Project 01 - Rename me
# ============================================================
def project_01():
    latte_price = 60
    cups = 3
    total = latte_price * cups
    print("total:", total)


# ============================================================
# Project 02 - Kill the magic numbers
# ============================================================
def project_02():
    PRICE = 250
    DISCOUNT = 0.14
    print(PRICE * (1 - DISCOUNT))


# ============================================================
# Project 03 - Docstrings
# ============================================================
def project_03():
    def is_adult(age):
        """Return True if age is 18 or more."""
        return age >= 18

    print(is_adult(20))
    print(is_adult.__doc__)


# ============================================================
# Project 04 - snake_case converter
# ============================================================
def project_04():
    name = input("Name: ")
    print(name.strip().lower().replace(" ", "_"))


# ============================================================
# Project 05 - One job each
# ============================================================
def project_05():
    def ask_name():
        return input("Name: ").strip().title()

    def greet(name):
        return f"Welcome, {name}!"

    print(greet(ask_name()))


# ============================================================
# Project 06 - Refactor the receipt
# ============================================================
def project_06():
    DISCOUNT_FROM = 200
    DISCOUNT_PERCENT = 10

    def subtotal(lines: list) -> int:
        return sum(price * qty for _, price, qty in lines)

    def discount_for(amount: float) -> int:
        return DISCOUNT_PERCENT if amount >= DISCOUNT_FROM else 0

    def format_line(name: str, qty: int, cost: float) -> str:
        return f"{name:<12} x{qty:<3}{cost:>4}"

    lines = [("Latte", 60, 2), ("Cake", 85, 1)]
    for name, price, qty in lines:
        print(format_line(name, qty, price * qty))
    sub = subtotal(lines)
    print(f"{'TOTAL':<17}{sub * (100 - discount_for(sub)) / 100}")


# ============================================================
# Project 07 - Menu from JSON text
# ============================================================
def project_07():
    MENU_JSON = '[{"name": "Latte", "price": 60}, {"name": "Mocha", "price": 65}, {"name": "Tea", "price": 25}]'
    menu = {row["name"]: row["price"] for row in json.loads(MENU_JSON)}
    for name, price in sorted(menu.items(), key=lambda kv: kv[1]):
        print(f"{name:<10}{price:>4}")


# ============================================================
# Project 08 - Check-list tester
# ============================================================
def project_08():
    results = []

    def check(name, condition):
        results.append(condition)
        print(f"{name}: {'ok' if condition else 'FAIL'}")

    def discount_for(amount):
        return 10 if amount >= 200 else 0

    EXTRA = {"S": 0, "M": 10, "L": 20}

    check("discount at 200", discount_for(200) == 10)
    check("no discount at 199", discount_for(199) == 0)
    check("large adds 20", 60 + EXTRA["L"] == 80)
    check("points per 10 EGP", 155 // 10 == 15)
    print(f"{sum(results)}/{len(results)} passed")


# ============================================================
# Project 09 - Mini Capsule Café (the whole course)
# ============================================================
def project_09():
    MENU = json.loads('{"latte": 60, "cake": 85, "tea": 25}')

    @dataclass
    class Customer:
        name: str
        points: int = 0

        def discount(self) -> int:
            return 10 if self.points >= 50 else 0

    def take_order() -> list:
        items = []
        while (item := input("Item: ").strip().lower()):
            if item in MENU:
                items.append(item)
            else:
                print("  not on the menu")
        return items

    def save(order: dict, path: str = "orders.json") -> int:
        try:
            with open(path, encoding="utf-8") as f:
                orders = json.load(f)
        except FileNotFoundError:
            orders = []
        orders.append(order)
        with open(path, "w", encoding="utf-8") as f:
            json.dump(orders, f, indent=2)
        return len(orders)

    customer = Customer("Sara", points=60)
    items = take_order()
    total = sum(MENU[i] for i in items) * (100 - customer.discount()) / 100
    print(f"{customer.name} pays {total} EGP ({customer.discount()}% off)")
    print("orders saved:", save({"customer": customer.name, "items": items, "total": total}))


# ============================================================
# Project 10 - Your learning tracker
# ============================================================
def project_10():
    WEEKLY_GOAL = 10
    sessions = [("pandas", 2), ("fastapi", 2), ("pandas", 1.5), ("sql", 1.5), ("pandas", 1)]

    hours = {}
    for topic, h in sessions:
        hours[topic] = hours.get(topic, 0) + h

    for topic, h in hours.items():
        print(f"{topic:<12}{float(h):>4} h")
    total = float(sum(hours.values()))
    print(f"total: {total} h / goal {WEEKLY_GOAL} h")
    print("best topic:", max(hours, key=hours.get))
    left = WEEKLY_GOAL - total
    print("goal reached!" if left <= 0 else f"keep going — {left} h left")


if __name__ == "__main__":
    choice = input("Project number (1-10): ").strip().zfill(2)
    globals()[f"project_{choice}"]()
