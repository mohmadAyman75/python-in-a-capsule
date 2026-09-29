"""Save and load orders (JSON) + export a report (CSV)."""
import csv
import json

ORDERS_FILE = "orders.json"


def load_orders():
    try:
        with open(ORDERS_FILE, encoding="utf-8") as f:
            return json.load(f)
    except FileNotFoundError:
        return []


def save_orders(orders):
    with open(ORDERS_FILE, "w", encoding="utf-8") as f:
        json.dump(orders, f, indent=2)


def export_report(orders, path="report.csv"):
    counts = {}
    for order in orders:
        for item, qty in order["cart"].items():
            counts[item] = counts.get(item, 0) + qty
    with open(path, "w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerow(["item", "sold"])
        writer.writerows(sorted(counts.items()))
    return counts
