# Episode 24 · Loop Tools: sorted, enumerate, zip

**sum, min, max, sorted, enumerate and zip**

## What you will learn

- Built-in helpers
- sorted() with options
- enumerate: Number + item
- zip: Walk two lists together
- Example: Ranking
- Capsule Café: Daily report

## Capsule Café — this episode

> **Joining here?** You don't need the old episodes: take the [`cafe.py` of episode 23](../episode-23-lists-in-memory/code/cafe.py) (140 lines) — its parts: 1. The sign · 2. The menu · 3. Hello · 4. The order · 5. The bill · 6. Pay · 7. The receipt.

Look for `# NEW 24` and `# CHANGED 24` in [`code/cafe.py`](code/cafe.py).

Python has ready-made loop tools — less `[i]`, less code.

| part | what we add | how |
|---|---|---|
| 2. The menu | a numbered menu, no `[i]` | `enumerate(zip(names, prices), start=1)` |
| 2. The menu | the cheapest item | `min(zip(prices, names))` |
| 7. The receipt | your order from A to Z | `sorted()` |

**The new lines:**

```python
# 2. The menu
for number, (item, price) in enumerate(zip(menu_names, menu_prices), start=1):   # CHANGED 24: no more [i]
    print(f"{number})", item, price, "EGP", sep="\t")
cheapest = min(zip(menu_prices, menu_names))           # NEW 24: the smallest (price, name) pair
print(f"Cheapest: {cheapest[1]} ({cheapest[0]} EGP)")  # NEW 24

# 7. The receipt
print("Your order:", ", ".join(sorted(order)))   # NEW 24: sorted() = a NEW list, A -> Z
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
Cheapest: Tea (20 EGP)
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

> **Next episode (25):** tuples — data that never changes, and unpacking.

## Files

| file | what is it |
|---|---|
| [`slides.pdf`](slides.pdf) | the episode slides |
| [`code/cafe.py`](code/cafe.py) | **Capsule Café** — the file at the end of this episode |
| [`code/`](code) | every example from the episode — run and change them |

---

[← Episode 23](../../phase-3-data-structures/episode-23-lists-in-memory) · [Phase 3](../README.md) · [Course home](../../README.md)
