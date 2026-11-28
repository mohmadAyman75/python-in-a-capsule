# Episode 36 · Recursion

**A function that calls itself — to solve a problem step by step**

## What you will learn

- What is recursion?
- The 2 rules
- Factorial: 4! = 4 × 3 × 2 × 1
- Example: Sum of digits
- Where it shines: Nested data
- Recursion vs loop

## Capsule Café — this episode

> **Joining here?** You don't need the old episodes: take the [`cafe.py` of episode 35](../episode-35-functions-as-objects-lambda-map-filter/code/cafe.py) (186 lines) — its parts: 0. Tools · 1. The sign · 2. The menu · 3. Hello · 4. The order · 5. The bill · 6. Pay · 7. The receipt.

Look for `# NEW 36` and `# CHANGED 36` in [`code/cafe.py`](code/cafe.py).

A function that **calls itself** — with a smaller number each time, until the base case.

| part | what we add | how |
|---|---|---|
| 0. Tools | `countdown(seconds)` | base case + smaller call |
| 7. The receipt | `countdown(3)` after *Thank you* | recursion |

**The new lines:**

```python
# 0. Tools
def countdown(seconds):                        # NEW 36: a function that calls itself
    """Count down to 0, then say the order is ready."""
    if seconds == 0:                           # 1) the base case: stop here
        print("Your order is ready. Enjoy :)")
        return
    print("Your order is ready in", seconds)
    countdown(seconds - 1)                     # 2) call itself with a smaller number

# 7. The receipt
countdown(3)                                   # NEW 36: while (16) -> for (17) -> recursion (36)
```

**The same countdown, 3 ways.** If a loop is simpler — use the loop.

| episode | way | the code |
|---|---|---|
| 16 | `while` | `seconds = 3` · `while seconds > 0:` · `seconds -= 1` |
| 17 | `for` | `for seconds in range(3, 0, -1):` |
| 36 | recursion | `countdown(seconds - 1)` |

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
4)      Cookie  30      EGP
5)      Special 75      EGP
Cheapest: Tea (20 EGP)
Today's special: Hot Chocolate 75 EGP
Spend 200 EGP or more: 10% off!
Capsule card: 5% off

Your name (Enter to skip): sara
Hi Sara - what would you like?
Do you have a Capsule card? (yes/no): yes
Add: tea, latte, cake, cookie, special - or: 2 latte, combo, cart, undo, done
Add: 2 tea
  + tea, tea
Add: combo
  + latte, cake
Add: undo
  - 1 cake
Add: cart
  2 x tea
  1 x latte
Add: special
  + special
Add: done
Total: 175 EGP
To pay: 166.25 EGP
You pay: 300

------------------------------
Name: Sara
Card: True
Items: 4
Your order: Latte, Special, Tea, Tea
Hot Chocolate x1 = 75 EGP
Latte x1 = 60 EGP
Tea x2 = 40 EGP
------------------------------
Total: 175 EGP
Discount: 8.75 EGP
To pay: 166.25 EGP
Paid: 300.00 EGP
Change: 133.75 EGP
------------------------------
You got 3 stars
Spend 25 EGP more for 1 more star
+ a FREE cookie for you!
==============================
Thank you, Sara! See you soon :)
Your order is ready in 3
Your order is ready in 2
Your order is ready in 1
Your order is ready. Enjoy :)
```
<!-- run:end -->

> **Next episode (37):** the phase project — **Capsule Café v0.4**: every part becomes a function.

## Files

| file | what is it |
|---|---|
| [`slides.pdf`](slides.pdf) | the episode slides |
| [`code/cafe.py`](code/cafe.py) | **Capsule Café** — the file at the end of this episode |
| [`code/`](code) | every example from the episode — run and change them |

---

[← Episode 35](../../phase-4-functions/episode-35-functions-as-objects-lambda-map-filter) · [Phase 4](../README.md) · [Course home](../../README.md)
