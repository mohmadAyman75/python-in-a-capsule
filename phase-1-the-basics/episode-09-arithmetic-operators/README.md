# Episode 09 · Arithmetic Operators

**Math in Python — and the clever tricks of // and %**

## What you will learn

- The operators
- // and % in real life
- The magic of %
- Order of operations
- Operators on strings
- Helpful functions
- Percentages
- Capsule Café: 10% off and loyalty stars

## Capsule Café — this episode

> Open **your `cafe.py` from [episode 08](../episode-08-input-and-type-casting/code/cafe.py)** and keep going.
> Same file — we only add. Look for `# NEW 09` and `# CHANGED 09` in [`code/cafe.py`](code/cafe.py).

| part | what we add | the operator |
|---|---|---|
| 1. The sign | `"=" * 30` — no need to type 30 signs | `*` on text |
| 2. The menu | `discount_percent = 10` and `star_price = 50` | — |
| 5. The bill | 10% off, and 1 star for every 50 EGP | `* /` · `//` · `%` |
| 6. Pay | the change now comes from `to_pay` | `-` |
| 7. The receipt | discount, to pay, stars | `"-" * 30` |

**The new lines:**

```python
# 2. The menu
discount_percent = 10    # NEW 09: opening week, 10% off everything
star_price = 50          # NEW 09: every 50 EGP = 1 star
print("Opening week: " + str(discount_percent) + "% off everything!")   # NEW 09

# 5. The bill
discount = total * discount_percent / 100      # NEW 09: 10% of the total
to_pay = total - discount                      # NEW 09
stars = total // star_price                    # NEW 09: how many 50s fit?  ( // )
next_star = star_price - total % star_price    # NEW 09: what is left?      ( % )
print("To pay:", to_pay, "EGP")                # NEW 09

# 6. Pay
change = paid - to_pay           # CHANGED 09: to_pay, not total
```

`//` and `%` work as a team: total = 185 → `185 // 50` = **3 stars**, `185 % 50` = 35 → **15 EGP** more for the next star.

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
Open now: True
Opening week: 10% off everything!

Your name: Sara
Hi Sara - what would you like?
How many tea? 2
How many latte? 1
How many cake? 1
Total: 185 EGP
To pay: 166.5 EGP
You pay: 200

------------------------------
Order for Sara
Tea x2
Latte x1
Cake x1
------------------------------
Total: 185 EGP
Discount: 18.5 EGP
To pay: 166.5 EGP
Paid: 200.0 EGP
Change: 33.5 EGP
------------------------------
Stars: 3
Spend 15 EGP more for 1 more star
------------------------------
Thank you, Sara! See you soon :)
```
<!-- run:end -->

> **Next episode (10):** questions with a True / False answer — the Capsule card, a free cookie and VIP.

## Files

| file | what is it |
|---|---|
| [`slides.pdf`](slides.pdf) | the episode slides |
| [`code/cafe.py`](code/cafe.py) | **Capsule Café** — the file at the end of this episode |
| [`code/`](code) | every example from the episode — run and change them |

---

[← Episode 08](../../phase-1-the-basics/episode-08-input-and-type-casting) · [Phase 1](../README.md) · [Course home](../../README.md)
