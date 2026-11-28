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

> Open **your `cafe.py` from [episode 16](../episode-16-while-loops/code/cafe.py)** and keep going.
> Look for `# NEW 17` and `# CHANGED 17` in [`code/cafe.py`](code/cafe.py).

| part | what we add | the range |
|---|---|---|
| 7. The receipt | a stars card with 10 boxes | `range(1, 11)` + `if` |
| the end | "Making item 1 of 5…" | `range(1, items + 1)` |
| the end | the countdown again — now with `for` | `range(3, 0, -1)` |

**The new lines:**

```python
# 7. The receipt
print("Stars card:", end=" ")                      # NEW 17: 10 boxes, 1 box = 1 star
for box in range(1, 11):                           # NEW 17: 1, 2, ... 10
    if box <= stars:
        print("[x]", end=" ")
    else:
        print("[ ]", end=" ")
print()                                            # NEW 17: end the line

# the end
items = tea_count + latte_count + cake_count + special_count     # NEW 17
for number in range(1, items + 1):                 # NEW 17: 1 ... items
    print(f"Making item {number} of {items}...")

for seconds in range(3, 0, -1):                    # CHANGED 17: while -> for: 3, 2, 1
    print("Your order is ready in", seconds)
```

**The same countdown, two ways:**

| `while` (episode 16) | `for` (episode 17) |
|---|---|
| `seconds = 3` · `while seconds > 0:` · `seconds -= 1` | `for seconds in range(3, 0, -1):` |
| you make the counter and change it | the counter is automatic |

Know how many times → `for`. Waiting for something → `while`.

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
Phone number: 01012345678
Phone OK: True
How many tea? 2
How many latte? 1
How many cake? 1
How many Spanish Latte? 0
Latte size? (S/M/L): m
Total: 185 EGP
To pay: 185.00 EGP
How many people will pay? 1
Each person pays 185.00 EGP
You pay: 200

------------------------------
Order #678  -  Sara
Phone: 010*****678
On your cup: S
Tea x2 = 40 EGP
Latte (M) x1 = 60 EGP
Cake x1 = 85 EGP
------------------------------
Total: 185 EGP
Discount: 0.00 EGP
To pay: 185.00 EGP
Split: 1 people, 185.00 EGP each
Paid: 200.00 EGP
Enough money: True
Change: 15.00 EGP
------------------------------
You got 3 stars
Stars card: [x] [x] [x] [ ] [ ] [ ] [ ] [ ] [ ] [ ]
Spend 15 EGP more for 1 more star
Level: Bronze
------------------------------
Thank you, Sara! See you soon :)
Making item 1 of 4...
Making item 2 of 4...
Making item 3 of 4...
Making item 4 of 4...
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
