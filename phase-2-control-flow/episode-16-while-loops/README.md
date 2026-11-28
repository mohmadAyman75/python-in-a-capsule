# Episode 16 · while Loops

**Repeat code as long as a condition is True**

## What you will learn

- Why loops?
- The while loop
- The 3 parts of a loop
- Trace the loop
- The infinite loop
- Example: ATM PIN (3 tries)
- Example: Ask until it’s right
- Example: Saving for a phone

## Capsule Café — this episode

> **Joining here?** You don't need the old episodes: take the [`cafe.py` of episode 15](../episode-15-nested-if-and-match-case/code/cafe.py) (129 lines) — its parts: 1. The sign · 2. The menu · 3. Hello · 4. The order · 5. The bill · 6. Pay · 7. The receipt.

Look for `# NEW 16` and `# CHANGED 16` in [`code/cafe.py`](code/cafe.py).

`while` looks like `if` — but it comes back and checks again.

| part | what we add | how |
|---|---|---|
| 6. Pay | `if` → `while`: keep asking until the money is enough | `while paid < to_pay:` |
| the end | a countdown: 3, 2, 1 | start · condition · change |

**The new lines:**

```python
# 6. Pay
while paid < to_pay:                           # CHANGED 16: if -> while = keep asking
    print(f"You need {to_pay - paid:.2f} EGP more!")
    paid = paid + float(input("Add: "))        # this line moves us out of the loop

# 7. The receipt
seconds = 3                                    # NEW 16: 1) start
while seconds > 0:                             # NEW 16: 2) condition
    print("Your order is ready in", seconds)
    seconds -= 1                               # 3) change
print("Your order is ready. Enjoy :)")         # NEW 16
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
Do you have a Capsule card? (yes/no): no
How many tea? 2
How many latte? 1
How many cake? 1
How many Spanish Latte? 0
Latte size? (S/M/L): s
Total: 175 EGP
To pay: 175.00 EGP
You pay: 100
You need 75.00 EGP more!
Add: 100

------------------------------
Order for Sara
Tea x2 = 40 EGP
Latte (S) x1 = 50 EGP
Cake x1 = 85 EGP
------------------------------
Total: 175 EGP
Discount: 0.00 EGP
To pay: 175.00 EGP
Paid: 200.00 EGP
Change: 25.00 EGP
------------------------------
You got 3 stars
Spend 25 EGP more for 1 more star
------------------------------
Thank you, Sara! See you soon :)
Your order is ready in 3
Your order is ready in 2
Your order is ready in 1
Your order is ready. Enjoy :)
```
<!-- run:end -->

> **Next episode (17):** `for` and `range` — the same countdown in 1 line, and a stars card.

## Files

| file | what is it |
|---|---|
| [`slides.pdf`](slides.pdf) | the episode slides |
| [`code/cafe.py`](code/cafe.py) | **Capsule Café** — the file at the end of this episode |
| [`code/`](code) | every example from the episode — run and change them |

---

[← Episode 15](../../phase-2-control-flow/episode-15-nested-if-and-match-case) · [Phase 2](../README.md) · [Course home](../../README.md)
