from datetime import datetime

def save_order(cart, total):
    time = datetime(2026, 9, 24, 14, 35).strftime("%H:%M")   # use now()
    items = ", ".join([f"{i} x{q}" for i, q in cart.items()])
    with open("orders.txt", "a", encoding="utf-8") as f:
        f.write(f"{time} | {items} | {total}\n")

def show_orders():
    try:
        with open("orders.txt", encoding="utf-8") as f:
            print(f.read().strip())
    except FileNotFoundError:
        print("no orders yet")

show_orders()
save_order({"latte": 2, "cookie": 1}, 150)
save_order({"tea": 1}, 25)
show_orders()
