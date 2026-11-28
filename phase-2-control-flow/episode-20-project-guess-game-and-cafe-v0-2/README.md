# Episode 20 · Project: Guess Game + Café v0.2

**Phase 2 project — a café program that keeps running and makes decisions**

> **Capsule Café v0.2** is finished in this episode: the same `cafe.py` we grew since episode 08,
> plus `random` — a new special every time and a lucky game.

## What you will learn

- Meet random
- Guess the number
- Capsule Café v0.2: a random special
- Capsule Café v0.2: the lucky game
- What we used in phase 2
- Assignment 2

## Capsule Café — this episode

> Open **your `cafe.py` from [episode 19](../episode-19-nested-loops-and-problem-solving/code/cafe.py)** and keep going.
> Look for `# NEW 20` and `# CHANGED 20` in [`code/cafe_v0_2.py`](code/cafe_v0_2.py).

| part | what we add | how |
|---|---|---|
| the top | a ready-made tool for random things | `import random` |
| 2. The menu | a new special every time | `random.choice(...)` |
| 5. The bill | the lucky game: guess 1–5 in 2 tries → 5% more off | `random.randint(1, 5)` · `for` · `break` · `else` |

**The new lines:**

```python
import random                            # NEW 20: a ready-made tool for random things

# 2. The menu
special = random.choice("Spanish Latte,Hot Chocolate,Mango Juice".split(","))   # CHANGED 20: a new special every time!

# 5. The bill
game_percent = 0                                   # NEW 20: the lucky game
play = input("Play the lucky game? (yes/no): ").strip().lower()   # NEW 20
if play == "yes":                                  # NEW 20
    secret = random.randint(1, 5)                  # a random number from 1 to 5
    for attempt in range(2):                       # 2 tries
        guess = input("  Guess a number from 1 to 5: ").strip()
        if guess == str(secret):
            game_percent = 5
            print("  You win: 5% more off!")
            break
        print("  No!")
    else:
        print(f"  It was {secret}. Next time!")
discount = discount + total * (coupon_percent + game_percent) / 100    # CHANGED 20: + the game
```

**What we used in v0.2** — all of phase 2 in one file:

| episode | idea | in the café |
|---|---|---|
| 14 | `if` / `elif` / `else` | discount rules, level, no `x0` lines |
| 15 | truthy, nested `if`, `match`, one-line if | *Guest*, latte size, card = free L, star / stars |
| 16 | `while` | phone check, pay until it is enough |
| 17 | `for` + `range` | stars card, making items, countdown |
| 18 | `while True`, `break`, `continue`, loop `else` | order item by item, coupon with 3 tries |
| 19 | nested loops | change in notes, stars card in 2 rows |
| 20 | `import random` | today's special, the lucky game |

**Run it:** (your special and the secret number will be different — that is `random`)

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
Open now: True
Spend 200 EGP or more: 10% off!
Capsule card: 5% off

Your name (Enter to skip): sara
Hi Sara - what would you like?
Do you have a Capsule card? (yes/no): yes
Phone number: 01012345678
Phone OK: True
Add items: tea, latte, cake or special. Type done to finish.
Add: tea
  + 1 tea
Add: tea
  + 1 tea
Add: latte
  + 1 latte
Add: cake
  + 1 cake
Add: special
  + 1 special
Add: done
Latte size? (S/M/L): L
Capsule card: LARGE for the price of M!
Coupon code (Enter = no coupon):
Play the lucky game? (yes/no): yes
  Guess a number from 1 to 5: 1
  No!
  Guess a number from 1 to 5: 2
  You win: 5% more off!
Total: 260 EGP
To pay: 221.00 EGP
How many people will pay? 2
Each person pays 110.50 EGP
You pay: 300

------------------------------
Order #678  -  Sara
Phone: 010*****678
On your cup: S
Tea x2 = 40 EGP
Latte (L) x1 = 60 EGP
Cake x1 = 85 EGP
Hot Chocolate x1 = 75 EGP
------------------------------
Total: 260 EGP
Discount: 39.00 EGP
To pay: 221.00 EGP
Split: 2 people, 110.50 EGP each
Paid: 300.00 EGP
Enough money: True
Change: 79.00 EGP
  50 EGP
  20 EGP
  5 EGP
  1 EGP
  1 EGP
  1 EGP
  1 EGP
------------------------------
You got 5 stars
Stars card:
[x] [x] [x] [x] [x]
[ ] [ ] [ ] [ ] [ ]
Spend 40 EGP more for 1 more star
Level: Silver
+ a FREE cookie for you!
You are a VIP :)
------------------------------
Thank you, Sara! See you soon :)
Making item 1 of 5...
Making item 2 of 5...
Making item 3 of 5...
Making item 4 of 5...
Making item 5 of 5...
Your order is ready in 3
Your order is ready in 2
Your order is ready in 1
Your order is ready. Enjoy :)
```
<!-- run:end -->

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
