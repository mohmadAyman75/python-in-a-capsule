"""Load the menu, save orders, export the report."""
import csv
import json

from models import Drink, MenuItem


def load_menu(path: str = "menu.json") -> dict[str, MenuItem]:
    with open(path, encoding="utf-8") as f:
        rows = json.load(f)
    menu = {}
    for row in rows:
        cls = Drink if row.pop("type") == "drink" else MenuItem
        menu[row["name"].lower()] = cls(**row)
    return menu


def save_orders(orders: list[dict], path: str = "orders.json") -> None:
    with open(path, "w", encoding="utf-8") as f:
        json.dump(orders, f, indent=2)


def export_report(orders: list[dict], path: str = "report.csv") -> dict:
    sold: dict[str, int] = {}
    for order in orders:
        for name, _size, qty, _cost in order["lines"]:
            sold[name] = sold.get(name, 0) + qty
    with open(path, "w", newline="", encoding="utf-8") as f:
        csv.writer(f).writerows([("item", "sold"), *sorted(sold.items())])
    return sold
