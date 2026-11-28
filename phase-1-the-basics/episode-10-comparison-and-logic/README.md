# Episode 10 · Comparison and Logic

**Questions with a True or False answer**

## What you will learn

- Comparison operators
- Comparing values
- = is not ==
- Logic: and, or, not
- Logic in real life
- Chained comparisons
- The famous trap
- Who goes first?

## Capsule Café — this episode

> Open **your `cafe.py` from [episode 09](../episode-09-arithmetic-operators/code/cafe.py)** and keep going.
> Same file — we only add. Look for `# NEW 10` in [`code/cafe.py`](code/cafe.py).

| part | what we add | the question |
|---|---|---|
| 3. Hello | do you have a Capsule card? | `== "yes"` |
| 5. The bill | free cookie? VIP? | `or` · `and` |
| 6. Pay | did you pay enough? | `>=` |
| 7. The receipt | print the 3 answers | — |

**The new lines:**

```python
# 3. Hello
has_card = input("Do you have a Capsule card? (yes/no): ") == "yes"   # NEW 10: True or False

# 5. The bill
free_cookie = total >= 200 or has_card         # NEW 10: one of them is enough
vip = has_card and stars >= 5                  # NEW 10: we need both

# 6. Pay
enough_money = paid >= to_pay    # NEW 10

# 7. The receipt
print("Enough money:", enough_money)           # NEW 10
print("Free cookie:", free_cookie)             # NEW 10
print("VIP:", vip)                             # NEW 10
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
Open now: True
Opening week: 10% off everything!

Your name: Sara
Hi Sara - what would you like?
Do you have a Capsule card? (yes/no): yes
How many tea? 2
How many latte? 1
How many cake? 1
Total: 185 EGP
To pay: 166.5 EGP
You pay: 200

------------------------------
Order for Sara
Tea x2
Latte x1
Cake x1
------------------------------
Total: 185 EGP
Discount: 18.5 EGP
To pay: 166.5 EGP
Paid: 200.0 EGP
Enough money: True
Change: 33.5 EGP
------------------------------
Stars: 3
Spend 15 EGP more for 1 more star
Free cookie: True
VIP: False
------------------------------
Thank you, Sara! See you soon :)
```
<!-- run:end -->

**Try it:**

- type `Yes` (capital Y) for the card → `has_card` is `False`! Python sees `"Yes"` and `"yes"` as different text. (Episode 12 fixes it.)
- pay less than you should → `Enough money: False` and the change is negative. (Episode 14 fixes it with `if`.)

> **Next episode (11):** the phone number — an order number, a hidden phone and a letter on your cup.

## Files

| file | what is it |
|---|---|
| [`slides.pdf`](slides.pdf) | the episode slides |
| [`code/cafe.py`](code/cafe.py) | **Capsule Café** — the file at the end of this episode |
| [`code/`](code) | every example from the episode — run and change them |

---

[← Episode 09](../../phase-1-the-basics/episode-09-arithmetic-operators) · [Phase 1](../README.md) · [Course home](../../README.md)
