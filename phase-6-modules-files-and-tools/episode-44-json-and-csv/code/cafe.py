import json

def load_orders(path="orders.json"):
    try:
        with open(path, encoding="utf-8") as f:
            return json.load(f)
    except FileNotFoundError:
        return []

def save_orders(orders, path="orders.json"):
    with open(path, "w", encoding="utf-8") as f:
        json.dump(orders, f, indent=2)

orders = load_orders()
orders.append({"time": "14:35", "cart": {"latte": 2}, "total": 120})
save_orders(orders)
print(len(load_orders()), "order(s) saved")
