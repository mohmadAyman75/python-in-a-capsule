# Episode 13 · Project: Capsule Café v0.1

**Phase 1 project — everything we learned in one real program**

> **Capsule Café v0.1** is finished in this episode: the same `cafe.py` we grew since episode 08,
> plus **today's special** and **split the bill**.

## What you will learn

- The whole file, part by part (1 → 7)
- Add a new item to every part: today's special
- Split the bill between friends
- Run it and test it
- Assignment 1

## Capsule Café — this episode

> Open **your `cafe.py` from [episode 12](../episode-12-string-methods-and-f-strings/code/cafe.py)** and keep going.
> Look for `# NEW 13` in [`code/cafe_v0_1.py`](code/cafe_v0_1.py).

**A new item touches every part of the file** — that is why we keep the parts in order:

| part | what we add |
|---|---|
| 2. The menu | `special = "Spanish Latte"` and its price |
| 4. The order | how many of the special? |
| 5. The bill | `special_total`, and add it to `total` |
| 6. Pay | split the bill: how many people will pay? |
| 7. The receipt | the special line + the split line |

**The new lines:**

```python
# 2. The menu
special = "Spanish Latte"    # NEW 13: change it every day!
special_price = 75           # NEW 13
print(f"Today's special: {special} {special_price} EGP")   # NEW 13

# 4. The order
special_count = int(input(f"How many {special}? "))    # NEW 13

# 5. The bill
special_total = special_count * special_price                     # NEW 13
total = tea_total + latte_total + cake_total + special_total      # CHANGED 13: + special_total

# 6. Pay
people = int(input("How many people will pay? "))   # NEW 13: split the bill
each = to_pay / people                              # NEW 13
print(f"Each person pays {each:.2f} EGP")           # NEW 13

# 7. The receipt
print(f"{special} x{special_count} = {special_total} EGP")    # NEW 13
print(f"Split: {people} people, {each:.2f} EGP each")         # NEW 13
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
Phone number: 010 1234 5678
Phone OK: True
How many tea? 2
How many latte? 1
How many cake? 1
How many Spanish Latte? 1
Total: 260 EGP
To pay: 234.00 EGP
How many people will pay? 2
Each person pays 117.00 EGP
You pay: 300

------------------------------
Order #678  -  Sara Ahmed
Phone: 010*****678
On your cup: S
Tea x2 = 40 EGP
Latte x1 = 60 EGP
Cake x1 = 85 EGP
Spanish Latte x1 = 75 EGP
------------------------------
Total: 260 EGP
Discount: 26.00 EGP
To pay: 234.00 EGP
Split: 2 people, 117.00 EGP each
Paid: 300.00 EGP
Enough money: True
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

## Files

| file | what is it |
|---|---|
| [`slides.pdf`](slides.pdf) | the episode slides |
| [`code/cafe_v0_1.py`](code/cafe_v0_1.py) | **Capsule Café v0.1** — the end of phase 1 (it is your `cafe.py`) |
| [`assignment.pdf`](assignment.pdf) | **the phase assignment** — 15 questions, 5 outputs, 10 projects |
| [`assignment_solutions.py`](assignment_solutions.py) | solutions for the 10 projects |

---

[← Episode 12](../../phase-1-the-basics/episode-12-string-methods-and-f-strings) · [Phase 1](../README.md) · [Course home](../../README.md)
