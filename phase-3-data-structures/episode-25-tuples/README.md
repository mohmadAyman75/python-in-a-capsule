# Episode 25 · Tuples

**Lists that can’t change — and the magic of unpacking**

## What you will learn

- What is a tuple?
- Tuples are immutable
- The one-item trap
- Unpacking
- Unpack the rest
- List vs tuple
- National ID: A birth date tuple
- A list of tuples

## Capsule Café — this episode

> **Joining here?** You don't need the old episodes: take the [`cafe.py` of episode 24](../episode-24-loop-tools-sorted-enumerate-zip/code/cafe.py) (143 lines) — its parts: 1. The sign · 2. The menu · 3. Hello · 4. The order · 5. The bill · 6. Pay · 7. The receipt.

Look for `# NEW 25` and `# CHANGED 25` in [`code/cafe.py`](code/cafe.py).

Some data must **never** change: the opening hours, the 3 specials. A **tuple** protects it.

| part | what we add | how |
|---|---|---|
| 1. The sign | the opening hours | a tuple + unpacking |
| 2. The menu | the 3 specials never change | `( )` instead of `[ ]` |
| 2. The menu | the cheapest — unpack the pair | `price, name = min(...)` |
| 7. The receipt | the item lines: a list of tuples + 1 loop | `for label, count, money in lines:` |

**The new lines:**

```python
# 1. The sign
hours = ("8 AM", "12 AM")                # NEW 25: a tuple = fixed data, it never changes
opens, closes = hours                    # NEW 25: unpacking: 1 tuple -> 2 variables
print(f"Open daily: {opens} - {closes}")  # CHANGED 25

# 2. The menu
specials = ("Spanish Latte", "Hot Chocolate", "Mango Juice")    # CHANGED 25: a tuple - these never change

cheapest_price, cheapest_name = min(zip(menu_prices, menu_names))   # CHANGED 25: unpack the pair
print(f"Cheapest: {cheapest_name} ({cheapest_price} EGP)")           # CHANGED 25

# 7. The receipt
lines = [                                      # CHANGED 25: a list of tuples (label, count, money)
    ("Tea", tea_count, tea_total),
    ("Latte", latte_count, latte_total),
    ("Cake", cake_count, cake_total),
    (special, special_count, special_total),
]
for label, count, money in lines:              # CHANGED 25: unpack each tuple in the for
    if count > 0:                              # no "x0" lines
        print(f"{label} x{count} = {money} EGP")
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

> **Next episode (26):** sets — each item once, and what you didn't try yet.

## Files

| file | what is it |
|---|---|
| [`slides.pdf`](slides.pdf) | the episode slides |
| [`code/cafe.py`](code/cafe.py) | **Capsule Café** — the file at the end of this episode |
| [`code/`](code) | every example from the episode — run and change them |

---

[← Episode 24](../../phase-3-data-structures/episode-24-loop-tools-sorted-enumerate-zip) · [Phase 3](../README.md) · [Course home](../../README.md)
