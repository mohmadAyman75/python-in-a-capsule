# Episode 20 · Project: Guess Game + Café v0.2

**Phase 2 project — a café program that keeps running and makes decisions**

> **Capsule Café v0.2** is finished in this episode: `random` — a new special every time — and a clean-up, so phase 3 starts light.


## What you will learn

- Meet random
- Guess the number
- Capsule Café v0.2: a random special
- Capsule Café v0.2: clean up
- What we used in phase 2
- Assignment 2

## Capsule Café — this episode

> **Joining here?** You don't need the old episodes: take the [`cafe.py` of episode 19](../episode-19-nested-loops-and-problem-solving/code/cafe.py) (175 lines) — its parts: 1. The sign · 2. The menu · 3. Hello · 4. The order · 5. The bill · 6. Pay · 7. The receipt.

Look for `# NEW 20` and `# CHANGED 20` (and `# REMOVED 20`) in [`code/cafe_v0_2.py`](code/cafe_v0_2.py).

The phase project: `import random` — a new special every time and 1 lucky customer in 10. Then the **clean-up**: the latte size, the coupon, VIP, the stars card and the countdown were practice for this phase. The café keeps its core, so phase 3 starts light.

| part | what we add | how |
|---|---|---|
| the top | a ready-made tool for random things | `import random` |
| 2. The menu | a new special every time | `random.choice(...)` |
| 7. The receipt | 1 customer in 10 gets a free cake | `random.randint(1, 10)` |
| everywhere | clean up the practice parts | `# REMOVED 20` notes |

**The new lines:**

```python
import random                                  # NEW 20: ready-made tools for random things

# 2. The menu
special = random.choice("Spanish Latte,Hot Chocolate,Mango Juice".split(","))   # CHANGED 20: a new special every time

# REMOVED 20: is_open - the sign already says when we are open

# 4. The order
# REMOVED 20: the latte size (size, latte_price) - our practice for match in episode 15

# 5. The bill
# REMOVED 20: the coupon (coupon_percent, code, attempt) and its discount line - our practice for for/else in episode 18

# REMOVED 20: vip - the free cookie is enough

# 7. The receipt
if latte_count > 0:
    print(f"Latte x{latte_count} = {latte_total} EGP")   # CHANGED 20

# REMOVED 20: the stars card (row, col, box) - our practice for loops in episodes 17 + 19

if random.randint(1, 10) == 1:                 # NEW 20: 1 customer in 10 is lucky
    print("Lucky you: a FREE cake today!")

# REMOVED 20: the countdown (seconds) - our practice for while/for in episodes 16 + 17
```

**Phase 2 in the café** — what stays and what was practice:

| episode | idea | in the café |
|---|---|---|
| 14 | `if` / `elif` / `else` | the discount rules, no `x0` lines — **stays** |
| 15 | truthy, `match`, nested `if`, one-line if | *Guest* and star/stars — **stay** · latte size — practice |
| 16 | `while` | pay until it is enough — **stays** · countdown — practice |
| 17 | `for` + `range` | stars card — practice |
| 18 | `while True`, `break`, `continue`, loop `else` | the order loop — **stays** · coupon — practice |
| 19 | nested loops | stars card in 2 rows — practice |
| 20 | `import random` | random special, lucky customer — **stay** |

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
```
<!-- run:end -->

> **Next episode (21):** lists — many values in one variable.

## Files

| file | what is it |
|---|---|
| [`slides.pdf`](slides.pdf) | the episode slides |
| [`code/cafe_v0_2.py`](code/cafe_v0_2.py) | **Capsule Café v0.2** — the end of phase 2 (it is your `cafe.py`) |
| [`code/`](code) | every example from the episode — run and change them |
| [`assignment.pdf`](assignment.pdf) | **the phase assignment** — 15 questions, 5 outputs, 10 projects |
| [`assignment_solutions.py`](assignment_solutions.py) | solutions for the 10 projects |

---

[← Episode 19](../../phase-2-control-flow/episode-19-nested-loops-and-problem-solving) · [Phase 2](../README.md) · [Course home](../../README.md)
