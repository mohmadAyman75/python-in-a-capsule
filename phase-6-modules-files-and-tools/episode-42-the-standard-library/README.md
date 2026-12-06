# Episode 42 · The Standard Library

**Batteries included — random, datetime, math, os and pathlib**

## What you will learn

- Batteries included
- random
- datetime: Dates and times
- Formatting dates
- math
- pathlib: Files and folders
- time: Wait and measure
- Capsule Café: Time and luck

## Capsule Café — this episode

> **Joining here?** You don't need the old episodes: take the café files from [episode 41](../episode-41-modules-and-imports/code) (`tools.py` 32 · `cafe_menu.py` 50 · `order.py` 49 · `cafe.py` 116 lines) and run `python cafe.py`.

Look for `# NEW 42` and `# CHANGED 42` in [`tools.py`](code/tools.py), [`cafe_menu.py`](code/cafe_menu.py), [`order.py`](code/order.py), [`cafe.py`](code/cafe.py).

Python comes with batteries: `datetime` puts the time on the receipt.

| part | what we add | how |
|---|---|---|
| `cafe.py` top | import what we need | `from datetime import datetime, timedelta` |
| the receipt | the date and time of the order | `datetime.now()` · `strftime()` |
| the receipt | ready in 10 minutes | `+ timedelta(minutes=10)` |

**The new lines:**

```python
# cafe.py
from datetime import datetime, timedelta       # NEW 42: dates and times

# cafe.py - The café, part by part
def print_receipt(name, order, cart, bill, paid, change):
    """Print the whole receipt."""
    print()
    print_line()
    print(f"Order for {name}")
    now = datetime.now()                       # NEW 42: the date and time right now
    print("Time:", now.strftime("%d/%m/%Y %H:%M"))
    ready = now + timedelta(minutes=10)        # NEW 42: 10 minutes from now
    print("Ready at:", ready.strftime("%H:%M"))
    print("Your order:", ", ".join(map(str.title, sorted(order))))
    labels = {"special": special}
    biggest_first = sorted(cart.items(), key=lambda pair: menu[pair[0]] * pair[1], reverse=True)
    for item, count in biggest_first:          # the most money first
        print(f"{labels.get(item, item.title())} x{count} = {menu[item] * count} EGP")
    print_line()
    print(f"Total: {bill['total']} EGP")
    print(f"Discount: {bill['discount']:.2f} EGP")
    print(f"To pay: {bill['to_pay']:.2f} EGP")
    print(f"Paid: {paid:.2f} EGP")
    print(f"Change: {change:.2f} EGP")
    print_line()
    star_word = "star" if bill["stars"] == 1 else "stars"
    print(f"You got {bill['stars']} {star_word}")
    print(f"Spend {bill['next_star']} EGP more for 1 more star")
    if bill["free_cookie"]:
        print("+ a FREE cookie for you!")
    if random.randint(1, 10) == 1:             # 1 customer in 10 is lucky
        print("Lucky you: a FREE cake today!")
    print_line(char="=")
    print(f"Thank you, {name}! See you soon :)")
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

> **Next episode (43):** files — the café remembers every order.

## Files

| file | what is it |
|---|---|
| [`slides.pdf`](slides.pdf) | the episode slides |
| [`code/cafe.py`](code/cafe.py) | **Capsule Café** — `cafe.py` + its modules: `tools.py`, `cafe_menu.py`, `order.py` |
| [`code/`](code) | every example from the episode — run and change them |

---

[← Episode 41](../../phase-6-modules-files-and-tools/episode-41-modules-and-imports) · [Phase 6](../README.md) · [Course home](../../README.md)
