# Episode 23 · Lists in Memory

**Aliases, copies and side effects — the most important list lesson**

## What you will learn

- Remember: Names point to values
- Aliases
- A real side effect
- Make a real copy
- == vs is
- sort() vs sorted()
- Don’t change a list while looping on it
- The nested trap

## Capsule Café — this episode

> **Joining here?** You don't need the old episodes: take the [`cafe.py` of episode 22](../episode-22-list-methods/code/cafe.py) (133 lines) — its parts: 1. The sign · 2. The menu · 3. Hello · 4. The order · 5. The bill · 6. Pay · 7. The receipt.

Look for `# NEW 23` and `# CHANGED 23` in [`code/cafe.py`](code/cafe.py).

The kitchen takes items **out** of its list. If it used *our* list, our order would be empty!

| part | what we add | how |
|---|---|---|
| the end | the kitchen gets a REAL copy and makes the items one by one | `order.copy()` · `pop(0)` |
| the end | our order is still full | `len(order)` |

**The new lines:**

```python
# 7. The receipt
kitchen = order.copy()                         # NEW 23: a REAL copy for the kitchen
# kitchen = order  would be an ALIAS (2 names, 1 list): pop() would empty our order too!
while kitchen:                                 # NEW 23: until the kitchen list is empty
    item = kitchen.pop(0)                      # take out the FIRST item
    print(f"Making {item}... ({len(kitchen)} left)")
print("Your order still has", len(order), "items")   # NEW 23: the copy kept it safe
```

**Run it:**

<!-- run:start -->
```
==============================
   Welcome to Capsule Café
==============================
Open daily: 8 AM - 12 AM

MENU
Tea     20      EGP
Latte   60      EGP
Cake    85      EGP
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

**Try the trap:** change `order.copy()` to just `order` — run it: *Your order still has 0 items*. Two names, one list.

> **Next episode (24):** `sorted`, `enumerate` and `zip` — a numbered menu and the cheapest item.

## Files

| file | what is it |
|---|---|
| [`slides.pdf`](slides.pdf) | the episode slides |
| [`code/cafe.py`](code/cafe.py) | **Capsule Café** — the file at the end of this episode |
| [`code/`](code) | every example from the episode — run and change them |

---

[← Episode 22](../../phase-3-data-structures/episode-22-list-methods) · [Phase 3](../README.md) · [Course home](../../README.md)
