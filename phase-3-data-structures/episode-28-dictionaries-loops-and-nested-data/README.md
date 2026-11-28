# Episode 28 · Dictionaries: Loops and Nested Data

**Loop over dicts and build real data structures**

## What you will learn

- Loop over a dict
- Two lists → one dict
- A list of dicts
- Nested data
- Lists of lists
- Pattern: Grouping
- Capsule Café: Order × menu

## Capsule Café — this episode

> **Joining here?** You don't need the old episodes: take the [`cafe.py` of episode 27](../episode-27-dictionaries/code/cafe.py) (152 lines) — its parts: 1. The sign · 2. The menu · 3. Hello · 4. The order · 5. The bill · 6. Pay · 7. The receipt.

Look for `# NEW 28` and `# CHANGED 28` (and `# REMOVED 28`) in [`code/cafe.py`](code/cafe.py).

Now the dicts do the work: **loop** over them, and the file gets **shorter**.

| part | what we add | how |
|---|---|---|
| 2. The menu | the menu prints itself from the dict | `menu.items()` |
| 5. The bill | 1 loop instead of 4 totals | `for item, count in cart.items():` |
| 7. The receipt | only what you ordered — no `x0` | loop over the cart |

**The new lines:**

```python
# 2. The menu
# REMOVED 28: menu_names, menu_prices - the dict already has the names AND the prices

for number, (item, price) in enumerate(menu.items(), start=1):   # CHANGED 28: items() = (key, value) pairs
    print(f"{number})", item.title(), price, "EGP", sep="\t")
cheapest_price, cheapest_name = min(zip(menu.values(), menu.keys()))   # CHANGED 28: (price, name) pairs
print(f"Cheapest: {cheapest_name.title()} ({cheapest_price} EGP)")    # CHANGED 28

# 4. The order
# REMOVED 28: tea_count, latte_count, cake_count, special_count - the cart dict has them all

# 5. The bill
total = 0                                      # CHANGED 28: one loop, not 4 lines
for item, count in cart.items():               # CHANGED 28: every (item, count) pair
    total += menu[item] * count                # price x count

# 7. The receipt
labels = {"tea": "Tea", "latte": "Latte", "cake": "Cake", "special": special}   # CHANGED 28
for item, count in cart.items():               # CHANGED 28: only what you ordered - no "x0"
    print(f"{labels[item]} x{count} = {menu[item] * count} EGP")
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

`menu_names`, `menu_prices` and the 4 `*_count` variables are gone — see the `# REMOVED 28` notes. Same café, fewer lines.

> **Next episode (29):** comprehensions — build lists and dicts in one line.

## Files

| file | what is it |
|---|---|
| [`slides.pdf`](slides.pdf) | the episode slides |
| [`code/cafe.py`](code/cafe.py) | **Capsule Café** — the file at the end of this episode |
| [`code/`](code) | every example from the episode — run and change them |

---

[← Episode 27](../../phase-3-data-structures/episode-27-dictionaries) · [Phase 3](../README.md) · [Course home](../../README.md)
