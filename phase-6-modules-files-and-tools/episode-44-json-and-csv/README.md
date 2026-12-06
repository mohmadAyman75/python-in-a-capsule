# Episode 44 · JSON and CSV

**Save lists and dicts — and open your data in Excel**

## What you will learn

- Text is not enough
- Save with json.dump
- Load with json.load
- dumps / loads: With strings
- Write a CSV
- Read a CSV with DictReader
- JSON vs CSV
- Capsule Café: Load and save

## Capsule Café — this episode

> **Joining here?** You don't need the old episodes: take the café files from [episode 43](../episode-43-working-with-files/code) (`tools.py` 32 · `cafe_menu.py` 50 · `order.py` 49 · `storage.py` 18 · `cafe.py` 123 lines) and run `python cafe.py`.

Look for `# NEW 44` and `# CHANGED 44` in [`tools.py`](code/tools.py), [`cafe_menu.py`](code/cafe_menu.py), [`order.py`](code/order.py), [`storage.py`](code/storage.py), [`cafe.py`](code/cafe.py).

A line of text is not enough: our orders are **dicts**. JSON keeps them as they are, CSV makes a table for Excel.

| part | what we add | how |
|---|---|---|
| `storage.py` | `orders.json`: load and save a list of dicts | `json.load` · `json.dump` |
| `storage.py` | `report.csv`: how many of each item we sold | `csv.writer` |
| `main()` | save the order as a dict + show the counts | — |

**The new lines:**

```python
# storage.py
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

# cafe.py
from storage import save_order, count_orders, export_report   # CHANGED 44

# cafe.py - main: the whole café in 10 lines
def main():                                    # read main() and you know the whole café
    """Serve 1 customer, from hello to the receipt."""
    check_menu()                               # a wrong price stops us here
    try:
        show_sign()
        print("Orders so far:", count_orders())   # read the file
        show_menu()
        name, has_card = say_hello()
        order = take_order()
        cart = make_cart(order)
        bill = make_bill(cart, has_card)
        paid, change = pay(bill["to_pay"])
        print_receipt(name, order, cart, bill, paid, change)
        save_order({                           # CHANGED 44: a dict -> JSON
            "time": datetime.now().strftime("%d/%m/%Y %H:%M"),
            "name": name,
            "cart": cart,
            "to_pay": round(bill["to_pay"], 2),
        })
        print("Sold so far:", export_report(), "-> report.csv")   # NEW 44
    except KeyboardInterrupt:                  # Ctrl+C -> a friendly goodbye
        print("\nOK, see you next time!")
    except Exception as e:                     # the last safety net
        print("Sorry, something went wrong:", e)
```

**Run it:**

<!-- run:start -->
```
==============================
   Welcome to Capsule Café
==============================
Open daily: 8 AM - 12 AM

Orders so far: 0
MENU
1)      Tea     20      EGP
2)      Latte   60      EGP
3)      Cake    85      EGP
4)      Cookie  30      EGP
5)      Special 75      EGP
Cheapest: Tea (20 EGP)
Today's special: Hot Chocolate 75 EGP
Spend 200 EGP or more: 10% off!
Capsule card: 5% off

Your name (Enter to skip): sara
Hi Sara - what would you like?
Do you have a Capsule card? (yes/no): yes
Add: tea, latte, cake, cookie, special - or: 2 latte, cart, undo, done
Add: 2 tea
  + tea, tea
Add: latte
  + latte
Add: cake
  + cake
Add: undo
  - 1 cake
Add: cart
  2 x tea
  1 x latte
Add: special
  + special
Add: done
Total: 175 EGP
To pay: 166.25 EGP
You pay: 300

------------------------------
Order for Sara
Time: 28/11/2026 14:35
Ready at: 14:45
Your order: Latte, Special, Tea, Tea
Hot Chocolate x1 = 75 EGP
Latte x1 = 60 EGP
Tea x2 = 40 EGP
------------------------------
Total: 175 EGP
Discount: 8.75 EGP
To pay: 166.25 EGP
Paid: 300.00 EGP
Change: 133.75 EGP
------------------------------
You got 3 stars
Spend 25 EGP more for 1 more star
+ a FREE cookie for you!
==============================
Thank you, Sara! See you soon :)
Sold so far: {'tea': 2, 'latte': 1, 'special': 1} -> report.csv
```
<!-- run:end -->

**Try it:** run the café, then open `report.csv` in Excel and `orders.json` in VS Code.

> **Next episode (45):** pip and virtual environments.

## Files

| file | what is it |
|---|---|
| [`slides.pdf`](slides.pdf) | the episode slides |
| [`code/cafe.py`](code/cafe.py) | **Capsule Café** — `cafe.py` + its modules: `tools.py`, `cafe_menu.py`, `order.py`, `storage.py` |
| [`code/`](code) | every example from the episode — run and change them |

---

[← Episode 43](../../phase-6-modules-files-and-tools/episode-43-working-with-files) · [Phase 6](../README.md) · [Course home](../../README.md)
