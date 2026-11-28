# Episode 17 · for Loops and range

**Repeat a known number of times — or go through every item**

## What you will learn

- The for loop
- range()
- Trace the loop
- Loop + if: Count things
- Example: Multiplication table
- for vs while
- Capsule Café: Loyalty card

## Capsule Café — this episode

> **Joining here?** You don't need the old episodes: take the [`cafe.py` of episode 16](../episode-16-while-loops/code/cafe.py) (136 lines) — its parts: 1. The sign · 2. The menu · 3. Hello · 4. The order · 5. The bill · 6. Pay · 7. The receipt.

Look for `# NEW 17` and `# CHANGED 17` in [`code/cafe.py`](code/cafe.py).

Know how many times → `for`. Waiting for something → `while`.

| part | what we add | how |
|---|---|---|
| the end | the countdown — now with `for` | `range(3, 0, -1)` |
| 7. The receipt | a stars card with 10 boxes | `range(1, 11)` + `if` |

**The new lines:**

```python
# 7. The receipt
print("Stars card:", end=" ")                  # NEW 17: 10 boxes, 1 box = 1 star
for box in range(1, 11):                       # NEW 17: 1, 2, ... 10
    if box <= stars:
        print("[x]", end=" ")
    else:
        print("[ ]", end=" ")
print()                                        # NEW 17

for seconds in range(3, 0, -1):                # CHANGED 17: while -> for: 3, 2, 1
    print("Your order is ready in", seconds)
```

**The same countdown, two ways:**

| episode | way | the code |
|---|---|---|
| 16 | `while` | `seconds = 3` · `while seconds > 0:` · `seconds -= 1` |
| 17 | `for` | `for seconds in range(3, 0, -1):` |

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
Today's special: Spanish Latte 75 EGP
Open now: True
Spend 200 EGP or more: 10% off!
Capsule card: 5% off

Your name (Enter to skip): sara
Hi Sara - what would you like?
Do you have a Capsule card? (yes/no): no
How many tea? 2
How many latte? 1
How many cake? 1
How many Spanish Latte? 0
Latte size? (S/M/L): m
Total: 185 EGP
To pay: 185.00 EGP
You pay: 200

------------------------------
Order for Sara
Tea x2 = 40 EGP
Latte (M) x1 = 60 EGP
Cake x1 = 85 EGP
------------------------------
Total: 185 EGP
Discount: 0.00 EGP
To pay: 185.00 EGP
Paid: 200.00 EGP
Change: 15.00 EGP
------------------------------
You got 3 stars
Stars card: [x] [x] [x] [ ] [ ] [ ] [ ] [ ] [ ] [ ]
Spend 15 EGP more for 1 more star
------------------------------
Thank you, Sara! See you soon :)
Your order is ready in 3
Your order is ready in 2
Your order is ready in 1
Your order is ready. Enjoy :)
```
<!-- run:end -->

> **Next episode (18):** `break`, `continue` and `else` — order item by item, and a coupon with 3 tries.

## Files

| file | what is it |
|---|---|
| [`slides.pdf`](slides.pdf) | the episode slides |
| [`code/cafe.py`](code/cafe.py) | **Capsule Café** — the file at the end of this episode |
| [`code/`](code) | every example from the episode — run and change them |

---

[← Episode 16](../../phase-2-control-flow/episode-16-while-loops) · [Phase 2](../README.md) · [Course home](../../README.md)
