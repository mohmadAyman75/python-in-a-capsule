# Episode 14 · if / elif / else

**Teach your program to make decisions**

## What you will learn

- Programs that decide
- The if statement
- Indentation matters
- if / else
- Many choices: elif
- The order matters
- National ID: Century and gender
- Capsule Café: Discount rules

## Capsule Café — this episode

> Open **your `cafe.py` from [episode 13 (Capsule Café v0.1)](../../phase-1-the-basics/episode-13-project-capsule-cafe-v0-1/code/cafe_v0_1.py)** and keep going.
> Look for `# NEW 14` and `# CHANGED 14` in [`code/cafe.py`](code/cafe.py).

In episode 10 the café only **said** True or False. Now it **decides**:

| part | what we add | how |
|---|---|---|
| 2. The menu | the discount rules on the menu | `card_percent = 5` |
| 5. The bill | 10% for 200 EGP or more — else 5% with a card — else nothing | `if` · `elif` · `else` |
| 5. The bill | a level: Gold, Silver or Bronze | `elif` — the biggest check first |
| 6. Pay | warn when the money is not enough | `if` |
| 7. The receipt | no more `x0` lines · the free cookie and VIP only when True | `if` |

**The new lines:**

```python
# 5. The bill
if total >= 200:                                   # CHANGED 14: the discount now has rules
    discount = total * discount_percent / 100
elif has_card:
    discount = total * card_percent / 100
else:
    discount = 0

if stars >= 10:                                    # NEW 14: check the biggest first
    level = "Gold"
elif stars >= 5:
    level = "Silver"
else:
    level = "Bronze"

# 6. Pay
if paid < to_pay:                                  # NEW 14
    print(f"You need {to_pay - paid:.2f} EGP more!")

# 7. The receipt
if tea_count > 0:                                  # CHANGED 14: no more "x0" lines
    print(f"Tea x{tea_count} = {tea_total} EGP")
if free_cookie:                                    # CHANGED 14: True -> we do something
    print("+ a FREE cookie for you!")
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

Your name: sara
Hi Sara - what would you like?
Do you have a Capsule card? (yes/no): yes
Phone number: 01012345678
Phone OK: True
How many tea? 2
How many latte? 1
How many cake? 1
How many Spanish Latte? 1
Total: 260 EGP
To pay: 234.00 EGP
How many people will pay? 2
Each person pays 117.00 EGP
You pay: 150
You need 84.00 EGP more!

------------------------------
Order #678  -  Sara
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
Paid: 150.00 EGP
Enough money: False
Change: -84.00 EGP
------------------------------
Stars: 5
Spend 40 EGP more for 1 more star
Level: Silver
+ a FREE cookie for you!
You are a VIP :)
------------------------------
Thank you, Sara! See you soon :)
```
<!-- run:end -->

**Try it:** pay less than *To pay* — the café warns you, but the receipt still shows a negative change. (Episode 16 fixes it with `while`.)

> **Next episode (15):** latte size with `match`, and *Guest* when you skip your name.

## Files

| file | what is it |
|---|---|
| [`slides.pdf`](slides.pdf) | the episode slides |
| [`code/cafe.py`](code/cafe.py) | **Capsule Café** — the file at the end of this episode |
| [`code/`](code) | every example from the episode — run and change them |

---

[← Episode 13](../../phase-1-the-basics/episode-13-project-capsule-cafe-v0-1) · [Phase 2](../README.md) · [Course home](../../README.md)
