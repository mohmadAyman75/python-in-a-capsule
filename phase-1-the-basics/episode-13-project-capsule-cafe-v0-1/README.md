# Episode 13 · Project: Capsule Café v0.1

**Phase 1 project — everything we learned in one real program**

> **Capsule Café v0.1** is finished in this episode: the same `cafe.py` we grew since episode 08, plus **today's special** — and a clean-up.


## What you will learn

- The whole file, part by part (1 → 7)
- Add a new item to every part: today's special
- Clean up: keep what the café needs
- Run it and test it
- Assignment 1

## Capsule Café — this episode

> **Joining here?** You don't need the old episodes: take the [`cafe.py` of episode 12](../episode-12-string-methods-and-f-strings/code/cafe.py) (110 lines) — its parts: 1. The sign  (print: episodes 04 + 05) · 2. The menu  (variables + types: episodes 06 + 07) · 3. Hello  (input: episode 08) · 4. The order  (int: episode 08) · 5. The bill  (episode 08) · 6. Pay  (float: episode 08) · 7. The receipt  (str: episode 08).

Look for `# NEW 13` and `# CHANGED 13` (and `# REMOVED 13`) in [`code/cafe_v0_1.py`](code/cafe_v0_1.py).

The phase project: add **today's special** to every part of the file — then **clean up**. The phone part (episode 11) and *Enough money* were practice: the café doesn't need them.

| part | what we add | how |
|---|---|---|
| 2. The menu | today's special and its price | 2 variables |
| 4. The order | how many of the special? | `int(input())` |
| 5. The bill | `special_total`, added to `total` | `+` |
| 7. The receipt | the special line | an f-string |
| 3. / 6. / 7. | clean up: phone, cup letter, *Enough money* | `# REMOVED 13` notes |

**The new lines:**

```python
# 2. The menu
special = "Spanish Latte"    # NEW 13: today's special - change it every day!
special_price = 75           # NEW 13

print(f"Today's special: {special} {special_price} EGP")   # NEW 13

# 3. Hello
# REMOVED 13: phone, phone_ok, order_number, hidden_phone, cup_letter - our practice for episode 11, the café does not need them

# 4. The order
special_count = int(input(f"How many {special}? "))    # NEW 13

# 5. The bill
special_total = special_count * special_price                    # NEW 13
total = tea_total + latte_total + cake_total + special_total     # CHANGED 13

# 6. Pay
paid = float(input("You pay: "))               # CHANGED 13

# REMOVED 13: paid_text, enough_money - 1 line is enough, and the change already says it

# 7. The receipt
print(f"Order for {name}")                     # CHANGED 13

print(f"{special} x{special_count} = {special_total} EGP")    # NEW 13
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
Opening week: 10% off everything!

Your name: sara ahmed
Hi Sara Ahmed - what would you like?
Do you have a Capsule card? (yes/no): YES
How many tea? 2
How many latte? 1
How many cake? 1
How many Spanish Latte? 1
Total: 260 EGP
To pay: 234.00 EGP
You pay: 300

------------------------------
Order for Sara Ahmed
Tea x2 = 40 EGP
Latte x1 = 60 EGP
Cake x1 = 85 EGP
Spanish Latte x1 = 75 EGP
------------------------------
Total: 260 EGP
Discount: 26.00 EGP
To pay: 234.00 EGP
Paid: 300.00 EGP
Change: 66.00 EGP
------------------------------
Stars: 5
Spend 40 EGP more for 1 more star
Free cookie: True
VIP: True
------------------------------
Thank you, Sara Ahmed! See you soon :)
```
<!-- run:end -->

**Try it:** change `special` to `"Hot Chocolate"` and `special_price` to `55` — run again. Two lines changed, and the menu, the question and the receipt all follow.

> **Next episode (14):** if / elif / else — the True / False answers start to decide.

## Files

| file | what is it |
|---|---|
| [`slides.pdf`](slides.pdf) | the episode slides |
| [`code/cafe_v0_1.py`](code/cafe_v0_1.py) | **Capsule Café v0.1** — the end of phase 1 (it is your `cafe.py`) |
| [`assignment.pdf`](assignment.pdf) | **the phase assignment** — 15 questions, 5 outputs, 10 projects |
| [`assignment_solutions.py`](assignment_solutions.py) | solutions for the 10 projects |

---

[← Episode 12](../../phase-1-the-basics/episode-12-string-methods-and-f-strings) · [Phase 1](../README.md) · [Course home](../../README.md)
