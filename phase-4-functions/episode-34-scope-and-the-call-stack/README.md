# Episode 34 · Scope and the Call Stack

**Where variables live — and what happens when you call a function**

## What you will learn

- Local variables
- A new frame for every call
- Reading global variables
- … but you can’t change them
- A tricky scope example
- The call stack
- Read the traceback bottom → top
- Capsule Café: No globals needed

## Capsule Café — this episode

> **Joining here?** You don't need the old episodes: take the [`cafe.py` of episode 33](../episode-33-args-and-kwargs/code/cafe.py) (160 lines) — its parts: 0. Tools · 1. The sign · 2. The menu · 3. Hello · 4. The order · 5. The bill · 6. Pay · 7. The receipt.

Look for `# NEW 34` and `# CHANGED 34` in [`code/cafe.py`](code/cafe.py).

No hidden changes: data goes **in** as a parameter and comes **out** with `return`.

| part | what we add | how |
|---|---|---|
| 0. Tools | `make_cart(order)` | in → out |
| 0. Tools | `cart_total(cart)` | in → out |
| 0. Tools | `discount_for(total, has_card)` — reads the settings, never changes them | early `return` |

**The new lines:**

```python
# 0. Tools
def make_cart(order):                          # NEW 34: data goes IN as a parameter ...
    """Return a dict item -> how many, in the menu order."""
    return {item: order.count(item) for item in menu if item in order}   # ... and OUT with return

def cart_total(cart):                          # NEW 34
    """Return the money for everything in the cart."""
    return sum([menu[item] * count for item, count in cart.items()])

def discount_for(total, has_card):             # NEW 34: it reads the settings, never changes them
    """Return the discount in EGP (the rules of episode 14)."""
    if total >= 200:
        return percent_of(total, discount_percent)
    if has_card:
        return percent_of(total, card_percent)
    return 0                                   # return stops the function: no else needed

# 4. The order
cart = make_cart(order)                        # CHANGED 34

# 5. The bill
total = cart_total(cart)                       # CHANGED 34

discount = discount_for(total, has_card)       # CHANGED 34: the rules live in 1 function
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
Add: special
  + special
Add: done
Total: 260 EGP
To pay: 234.00 EGP
You pay: 300

------------------------------
Name: Sara
Card: True
Items: 5
Your order: cake, latte, special, tea, tea
Tea x2 = 40 EGP
Latte x1 = 60 EGP
Cake x1 = 85 EGP
Hot Chocolate x1 = 75 EGP
------------------------------
Total: 260 EGP
Discount: 26.00 EGP
To pay: 234.00 EGP
Paid: 300.00 EGP
Change: 66.00 EGP
------------------------------
You got 5 stars
Spend 40 EGP more for 1 more star
+ a FREE cookie for you!
==============================
Thank you, Sara! See you soon :)
```
<!-- run:end -->

**The call stack:** `discount_for()` calls `percent_of()` — the top call runs first, then Python goes back down.

> **Next episode (35):** functions are values too — a dict of functions, `key=` and `lambda`.

## Files

| file | what is it |
|---|---|
| [`slides.pdf`](slides.pdf) | the episode slides |
| [`code/cafe.py`](code/cafe.py) | **Capsule Café** — the file at the end of this episode |
| [`code/`](code) | every example from the episode — run and change them |

---

[← Episode 33](../../phase-4-functions/episode-33-args-and-kwargs) · [Phase 4](../README.md) · [Course home](../../README.md)
