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

> Open **your `cafe.py` from [episode 18](../episode-18-break-continue-and-else/code/cafe.py)** and keep going.
> Look for `# NEW 19` and `# CHANGED 19` in [`code/cafe.py`](code/cafe.py).

| part | what we add | how |
|---|---|---|
| 7. The receipt | give the change in notes, the biggest first | a `while` inside a `for` |
| 7. The receipt | the stars card: 2 rows × 5 boxes | a `for` inside a `for` |

**Solve it by hand first:** the change is 66 EGP → one 50 (16 left) → one 10 (6 left) → one 5 (1 left) → one 1. Done.
Now the code just does the same steps:

```python
left = int(change)                                 # NEW 19: the change in notes, biggest first
for note_text in "200 100 50 20 10 5 1".split():   # NEW 19: outer loop = every note
    note = int(note_text)
    while left >= note:                            # inner loop = how many of this note
        print(f"  {note} EGP")
        left -= note

print("Stars card:")                               # CHANGED 19: 2 rows x 5 boxes
for row in range(2):                               # CHANGED 19: outer loop = the rows
    for col in range(1, 6):                        # inner loop = the boxes in one row
        box = row * 5 + col                        # row 0: boxes 1-5, row 1: boxes 6-10
        if box <= stars:
            print("[x]", end=" ")
        else:
            print("[ ]", end=" ")
    print()                                        # new row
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
Total: 260 EGP
To pay: 234.00 EGP
How many people will pay? 2
Each person pays 117.00 EGP
You pay: 300

------------------------------
Order #678  -  Sara
Phone: 010*****678
On your cup: S
Tea x2 = 40 EGP
Latte (L) x1 = 60 EGP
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
  50 EGP
  10 EGP
  5 EGP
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

> **Next episode (20):** the phase project — `random`, a lucky game, and **Capsule Café v0.2**.

## Files

| file | what is it |
|---|---|
| [`slides.pdf`](slides.pdf) | the episode slides |
| [`code/cafe.py`](code/cafe.py) | **Capsule Café** — the file at the end of this episode |
| [`code/`](code) | every example from the episode — run and change them |

---

[← Episode 18](../../phase-2-control-flow/episode-18-break-continue-and-else) · [Phase 2](../README.md) · [Course home](../../README.md)
