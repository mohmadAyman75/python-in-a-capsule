"""Capsule Café - storage.py: save the orders in a file, so the café remembers them."""   # NEW 43

ORDERS_FILE = "orders.txt"                     # NEW 43: a CAPITAL name = a setting


def save_order(line):                          # NEW 43
    """Add 1 line at the end of the orders file."""
    with open(ORDERS_FILE, "a", encoding="utf-8") as f:   # "a" = add at the end
        f.write(line + "\n")


def count_orders():                            # NEW 43
    """Return how many orders the file has: 0 if there is no file yet."""
    try:
        with open(ORDERS_FILE, encoding="utf-8") as f:
            return len(f.readlines())
    except FileNotFoundError:                  # the first time: no file yet
        return 0
