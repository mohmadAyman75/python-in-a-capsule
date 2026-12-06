# Episode 41 · Modules and Imports

**Split your code into files — and use code others wrote**

## What you will learn

- What is a module?
- 3 ways to import
- Write your own module
- if __name__ == "__main__":
- Explore a module
- Capsule Café: Split into files

## Capsule Café — this episode

> **Joining here?** You don't need the old episodes: take the [`cafe.py` of episode 40](../../phase-5-errors-and-debugging/episode-40-debugging-in-vs-code-and-cafe-v0-5/code/cafe_v0_5.py) (**v0.5**: 231 lines) — start reading at `main()`.

Look for `# NEW 41` and `# CHANGED 41` in [`tools.py`](code/tools.py), [`cafe_menu.py`](code/cafe_menu.py), [`order.py`](code/order.py), [`cafe.py`](code/cafe.py).

One long file → **4 small files**, each with one job. The code inside is the **same code** — it only moved, so the new lines are just the `import` lines.

| file | what is inside | its job |
|---|---|---|
| `tools.py` | `print_line`, `percent_of`, `ask_yes`, `ask_money` + a little test | helpers for any program |
| `cafe_menu.py` | the menu, today's special, the rules, `show_menu`, `make_cart`, `cart_total`, `discount_for` | everything that knows the prices |
| `order.py` | `add_items`, `undo`, `show_cart`, `commands`, `take_order` | taking the order |
| `cafe.py` | the sign, hello, bill, pay, receipt and `main()` | the café, step by step |

**The new lines:**

```python
# tools.py
"""Capsule Café - tools.py: small helpers that know nothing about the café."""   # NEW 41

if __name__ == "__main__":                     # NEW 41: runs only when you run tools.py itself
    print("percent_of(200, 10) ->", percent_of(200, 10))
    print_line()

# cafe_menu.py
"""Capsule Café - cafe_menu.py: the menu, today's special and the discount rules."""   # NEW 41

from tools import percent_of                   # NEW 41: import from OUR module

# order.py
"""Capsule Café - order.py: take the order, item by item."""   # NEW 41
from cafe_menu import menu, make_cart          # NEW 41

# cafe.py
from tools import print_line, ask_yes, ask_money          # NEW 41: import from OUR files
from cafe_menu import (menu, special, star_price, check_menu, show_menu,   # NEW 41
                       make_cart, cart_total, discount_for)
from order import take_order                   # NEW 41

# cafe.py - main: the whole café in 10 lines
if __name__ == "__main__":                     # NEW 41: run main() only when you run cafe.py
    main()
```

**Run it:**

<!-- run:start -->
```
==============================
   Welcome to Capsule Café
==============================
Open daily: 8 AM - 12 AM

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

**Try it:** run `python tools.py` — only the little test runs. Run `python cafe.py` — the café runs, and the test doesn't. That is `if __name__ == "__main__":`.

> **Next episode (42):** the standard library — the date and time on the receipt.

## Files

| file | what is it |
|---|---|
| [`slides.pdf`](slides.pdf) | the episode slides |
| [`code/cafe.py`](code/cafe.py) | **Capsule Café** — `cafe.py` + its modules: `tools.py`, `cafe_menu.py`, `order.py` |
| [`code/`](code) | every example from the episode — run and change them |

---

[← Episode 40](../../phase-5-errors-and-debugging/episode-40-debugging-in-vs-code-and-cafe-v0-5) · [Phase 6](../README.md) · [Course home](../../README.md)
