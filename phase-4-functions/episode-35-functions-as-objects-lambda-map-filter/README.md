# Episode 35 · Functions as Objects: lambda, map, filter

**Functions are values too — pass them around**

## What you will learn

- Functions are objects
- Functions as arguments
- The real use: key=
- lambda: A tiny function
- map: Do it to every item
- filter: Keep some items
- Map / filter vs comprehension
- Capsule Café: Sort the menu

## Capsule Café — this episode

> **Joining here?** You don't need the old episodes: take the [`cafe.py` of episode 34](../episode-34-scope-and-the-call-stack/code/cafe.py) (174 lines) — its parts: 0. Tools · 1. The sign · 2. The menu · 3. Hello · 4. The order · 5. The bill · 6. Pay · 7. The receipt.

Look for `# NEW 35` and `# CHANGED 35` in [`code/cafe.py`](code/cafe.py).

A function is a value: put it in a dict, or give it to `sorted` / `min` as `key=`.

| part | what we add | how |
|---|---|---|
| 0. Tools | `undo`, `combo`, `show_cart` | small functions |
| 4. The order | a dict of functions — no more 3 `if`s | `commands[item](order)` |
| 2. The menu | the cheapest item | `min(menu, key=menu.get)` |
| 7. The receipt | the most money first | `sorted(..., key=lambda pair: ...)` |
| 7. The receipt | every item in Title Case | `map(str.title, ...)` |

**The new lines:**

```python
# 0. Tools
def undo(order):                               # NEW 35
    """Take out the last item."""
    if order:                                  # an empty list is falsy
        print(f"  - 1 {order.pop()}")

def combo(order):                              # NEW 35
    """Latte + cake in 1 word."""
    add_items(order, "latte", "cake")

def show_cart(order):                          # NEW 35
    """Print the cart so far."""
    for item, count in make_cart(order).items():
        print(f"  {count} x {item}")

# 2. The menu
cheapest = min(menu, key=menu.get)             # NEW 35: key = a function that gives the price
print(f"Cheapest: {cheapest.title()} ({menu[cheapest]} EGP)")   # NEW 35

# 4. The order
commands = {"undo": undo, "combo": combo, "cart": show_cart}   # NEW 35: a dict of FUNCTIONS (no ())

while True:                                    # forever ... until break
    item = input("Add: ").strip().lower()
    if item == "done":
        break                                  # leave the loop
    if item in commands:                       # CHANGED 35: undo, combo or cart
        commands[item](order)                  # pick the function, then call it
        continue
    how_many = 1                               # "2 latte" -> 2 lattes
    parts = item.split()                       # "2 latte" -> ["2", "latte"]
    if len(parts) == 2 and parts[0].isdigit():
        how_many, item = int(parts[0]), parts[1]
    if item not in menu:                       # in = is it a key?
        print("  Not on the menu!")
        continue                               # skip the lines below, ask again
    add_items(order, *([item] * how_many))     # * spreads the list into items

# 7. The receipt
print("Your order:", ", ".join(map(str.title, sorted(order))))   # CHANGED 35: map() = do it to every item

biggest_first = sorted(cart.items(), key=lambda pair: menu[pair[0]] * pair[1], reverse=True)   # NEW 35
for item, count in biggest_first:              # CHANGED 35: the most money first
    print(f"{labels.get(item, item.title())} x{count} = {menu[item] * count} EGP")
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
Add: tea, latte, cake, cookie, special - or: 2 latte, combo, cart, undo, done
Add: 2 tea
  + tea, tea
Add: combo
  + latte, cake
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
Name: Sara
Card: True
Items: 4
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

> **Next episode (36):** recursion — the countdown, a 3rd way.

## Files

| file | what is it |
|---|---|
| [`slides.pdf`](slides.pdf) | the episode slides |
| [`code/cafe.py`](code/cafe.py) | **Capsule Café** — the file at the end of this episode |
| [`code/`](code) | every example from the episode — run and change them |

---

[← Episode 34](../../phase-4-functions/episode-34-scope-and-the-call-stack) · [Phase 4](../README.md) · [Course home](../../README.md)
