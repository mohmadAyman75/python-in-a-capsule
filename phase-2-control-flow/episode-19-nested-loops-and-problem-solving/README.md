# Episode 19 · Nested Loops and Problem Solving

**Loops inside loops — and how to think like a programmer**

## What you will learn

- A loop inside a loop
- Example: Multiplication grid
- Patterns
- Combinations
- How to solve a problem
- Problem: Prime numbers under 30
- Primes: The code
- Capsule Café: Price board

## Capsule Café — this episode

> **Joining here?** You don't need the old episodes: take the [`cafe.py` of episode 18](../episode-18-break-continue-and-else/code/cafe.py) (173 lines) — its parts: 1. The sign · 2. The menu · 3. Hello · 4. The order · 5. The bill · 6. Pay · 7. The receipt.

Look for `# NEW 19` and `# CHANGED 19` in [`code/cafe.py`](code/cafe.py).

A loop inside a loop: the outer one makes the rows, the inner one fills each row.

| part | what we add | how |
|---|---|---|
| 7. The receipt | the stars card: 2 rows × 5 boxes | a `for` inside a `for` |

**The new lines:**

```python
# 7. The receipt
print("Stars card:")                           # CHANGED 19: 2 rows x 5 boxes
for row in range(2):                           # CHANGED 19: outer loop = the rows
    for col in range(1, 6):                    # inner loop = the boxes in 1 row
        box = row * 5 + col                    # row 0: 1-5, row 1: 6-10
        if box <= stars:
            print("[x]", end=" ")
        else:
            print("[ ]", end=" ")
    print()                                    # new row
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
Today's special: Spanish Latte 75 EGP
Open now: True
Spend 200 EGP or more: 10% off!
Capsule card: 5% off

Your name (Enter to skip): sara
Hi Sara - what would you like?
Do you have a Capsule card? (yes/no): yes
Add (tea, latte, cake, special or done): tea
  + 1 tea
Add (tea, latte, cake, special or done): tea
  + 1 tea
Add (tea, latte, cake, special or done): latte
  + 1 latte
Add (tea, latte, cake, special or done): cake
  + 1 cake
Add (tea, latte, cake, special or done): special
  + 1 special
Add (tea, latte, cake, special or done): done
Latte size? (S/M/L): L
Coupon code (Enter = none):
Total: 260 EGP
To pay: 234.00 EGP
You pay: 300

------------------------------
Order for Sara
Tea x2 = 40 EGP
Latte (L) x1 = 60 EGP
Cake x1 = 85 EGP
Spanish Latte x1 = 75 EGP
------------------------------
Total: 260 EGP
Discount: 26.00 EGP
To pay: 234.00 EGP
Paid: 300.00 EGP
Change: 66.00 EGP
------------------------------
You got 5 stars
Stars card:
[x] [x] [x] [x] [x]
[ ] [ ] [ ] [ ] [ ]
Spend 40 EGP more for 1 more star
+ a FREE cookie for you!
You are a VIP :)
------------------------------
Thank you, Sara! See you soon :)
Your order is ready in 3
Your order is ready in 2
Your order is ready in 1
Your order is ready. Enjoy :)
```
<!-- run:end -->

> **Next episode (20):** the phase project — `random`, and a clean-up → **Capsule Café v0.2**.

## Files

| file | what is it |
|---|---|
| [`slides.pdf`](slides.pdf) | the episode slides |
| [`code/cafe.py`](code/cafe.py) | **Capsule Café** — the file at the end of this episode |
| [`code/`](code) | every example from the episode — run and change them |

---

[← Episode 18](../../phase-2-control-flow/episode-18-break-continue-and-else) · [Phase 2](../README.md) · [Course home](../../README.md)
