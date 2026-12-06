"""Capsule Café - storage.py: save the orders in a file, so the café remembers them."""
import csv                                     # NEW 44
import json                                    # NEW 44

ORDERS_FILE = "orders.json"                    # CHANGED 44: JSON keeps lists and dicts
REPORT_FILE = "report.csv"                     # NEW 44: opens in Excel


def load_orders():                             # NEW 44: file -> Python
    """Return the list of saved orders: [] if there is no file yet."""
    try:
        with open(ORDERS_FILE, encoding="utf-8") as f:
            return json.load(f)
    except FileNotFoundError:
        return []


def save_order(order):                         # CHANGED 44: a dict, not a line of text
    """Add 1 order (a dict) to the orders file."""
    orders = load_orders()
    orders.append(order)
    with open(ORDERS_FILE, "w", encoding="utf-8") as f:
        json.dump(orders, f, indent=2)         # Python -> file


def count_orders():                            # CHANGED 44
    """Return how many orders are saved."""
    return len(load_orders())


def export_report():                           # NEW 44: a report for Excel
    """Count every item sold, save it in report.csv, and return the counts."""
    counts = {}
    for order in load_orders():
        for item, count in order["cart"].items():
            counts[item] = counts.get(item, 0) + count
    with open(REPORT_FILE, "w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerow(["item", "sold"])     # the header row
        writer.writerows(sorted(counts.items()))
    return counts
