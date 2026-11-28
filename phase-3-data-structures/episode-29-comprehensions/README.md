# Episode 29 · Comprehensions

**Build lists and dicts in one clean line**

## What you will learn

- The same thing in one line
- With a filter
- Transform every item
- If / else inside
- Dict comprehensions
- When not to use them
- Capsule Café: Happy hour prices

## Capsule Café — this episode

> **Joining here?** You don't need the old episodes: take the [`cafe.py` of episode 28](../episode-28-dictionaries-loops-and-nested-data/code/cafe.py) (138 lines) — its parts: 1. The sign · 2. The menu · 3. Hello · 4. The order · 5. The bill · 6. Pay · 7. The receipt.

Look for `# NEW 29` and `# CHANGED 29` in [`code/cafe.py`](code/cafe.py).

A loop that builds a list (or a dict) → **one clean line**.

| part | what we add | how |
|---|---|---|
| 2. The menu | items under 50 EGP | `[... for ... if ...]` |
| 4. The order | the cart in 1 line | a dict comprehension |
| 5. The bill | the total in 1 line | `sum([...])` |

**The new lines:**

```python
# 2. The menu
budget = [item.title() for item, price in menu.items() if price < 50]   # NEW 29: keep only some
print("Under 50 EGP:", ", ".join(budget))                               # NEW 29

# 4. The order
cart = {item: order.count(item) for item in menu if item in order}   # CHANGED 29: a dict in 1 line

# 5. The bill
total = sum([menu[item] * count for item, count in cart.items()])   # CHANGED 29: the loop in 1 line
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
4)      Special 75      EGP
Cheapest: Tea (20 EGP)
Under 50 EGP: Tea
Today's special: Hot Chocolate 75 EGP
Spend 200 EGP or more: 10% off!
Capsule card: 5% off

Your name (Enter to skip): sara
Hi Sara - what would you like?
Do you have a Capsule card? (yes/no): yes
Add (tea, latte, cake, special, undo or done): tea
  + 1 tea
Add (tea, latte, cake, special, undo or done): tea
  + 1 tea
Add (tea, latte, cake, special, undo or done): latte
  + 1 latte
Add (tea, latte, cake, special, undo or done): cake
  + 1 cake
Add (tea, latte, cake, special, undo or done): special
  + 1 special
Add (tea, latte, cake, special, undo or done): done
Total: 260 EGP
To pay: 234.00 EGP
You pay: 300

------------------------------
Order for Sara
Your order: cake, latte, special, tea, tea
Different items: 4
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
------------------------------
Thank you, Sara! See you soon :)
Making tea... (4 left)
Making tea... (3 left)
Making latte... (2 left)
Making cake... (1 left)
Making special... (0 left)
Your order still has 5 items
```
<!-- run:end -->

> **Next episode (30):** the phase project — **Capsule Café v0.3**.

## Files

| file | what is it |
|---|---|
| [`slides.pdf`](slides.pdf) | the episode slides |
| [`code/cafe.py`](code/cafe.py) | **Capsule Café** — the file at the end of this episode |
| [`code/`](code) | every example from the episode — run and change them |

---

[← Episode 28](../../phase-3-data-structures/episode-28-dictionaries-loops-and-nested-data) · [Phase 3](../README.md) · [Course home](../../README.md)
