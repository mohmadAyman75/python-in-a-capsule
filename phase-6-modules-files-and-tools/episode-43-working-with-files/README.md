# Episode 43 · Working with Files

**Save data to storage so it survives when the program ends**

## What you will learn

- Why files? Remember episode 02
- Write a file
- Read a file
- File modes
- Append: A log file
- Always say encoding="utf-8"
- Capsule Café: Orders that stay

## Capsule Café — this episode

> **Joining here?** You don't need the old episodes: take the café files from [episode 42](../episode-42-the-standard-library/code) (`tools.py` 32 · `cafe_menu.py` 50 · `order.py` 49 · `cafe.py` 119 lines) and run `python cafe.py`.

Look for `# NEW 43` and `# CHANGED 43` in [`tools.py`](code/tools.py), [`cafe_menu.py`](code/cafe_menu.py), [`order.py`](code/order.py), [`storage.py`](code/storage.py), [`cafe.py`](code/cafe.py).

Variables live in RAM and die with the program. A **file** stays — now the café remembers.

| part | what we add | how |
|---|---|---|
| `storage.py` (new) | `save_order()`: 1 line at the end of `orders.txt` | `open(..., "a")` · `with` |
| `storage.py` | `count_orders()`: 0 the first time | `except FileNotFoundError` |
| `main()` | *Orders so far* + save after the receipt | — |

**The new lines:**

```python
# storage.py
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

# cafe.py
from storage import save_order, count_orders   # NEW 43

# cafe.py - main: the whole café in 10 lines
def main():                                    # read main() and you know the whole café
    """Serve 1 customer, from hello to the receipt."""
    check_menu()                               # a wrong price stops us here
    try:
        show_sign()
        print("Orders so far:", count_orders())   # NEW 43: read the file
        show_menu()
        name, has_card = say_hello()
        order = take_order()
        cart = make_cart(order)
        bill = make_bill(cart, has_card)
        paid, change = pay(bill["to_pay"])
        print_receipt(name, order, cart, bill, paid, change)
        time = datetime.now().strftime("%d/%m/%Y %H:%M")
        save_order(f"{time} | {name} | {', '.join(order)} | {bill['to_pay']:.2f}")   # NEW 43: write the file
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
```
<!-- run:end -->

**Try it:** run the café twice — the second time it says *Orders so far: 1*. Open `orders.txt`.

> **Next episode (44):** JSON and CSV — save real dicts, and a report for Excel.

## Files

| file | what is it |
|---|---|
| [`slides.pdf`](slides.pdf) | the episode slides |
| [`code/cafe.py`](code/cafe.py) | **Capsule Café** — `cafe.py` + its modules: `tools.py`, `cafe_menu.py`, `order.py`, `storage.py` |
| [`code/`](code) | every example from the episode — run and change them |

---

[← Episode 42](../../phase-6-modules-files-and-tools/episode-42-the-standard-library) · [Phase 6](../README.md) · [Course home](../../README.md)
