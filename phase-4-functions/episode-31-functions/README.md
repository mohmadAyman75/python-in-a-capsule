# Episode 31 · Functions

**Write a piece of code once — use it everywhere**

## What you will learn

- Why functions?
- Define, then call
- Parameters: Give it input
- return: Give a result back
- Anatomy of a function
- print vs return
- return stops the function
- National ID as a function

## Capsule Café — this episode

> **Joining here?** You don't need the old episodes: take the [`cafe.py` of episode 30](../../phase-3-data-structures/episode-30-project-capsule-cafe-v0-3/code/cafe_v0_3.py) (**v0.3**, 135 lines) — its parts: 1. The sign · 2. The menu · 3. Hello · 4. The order · 5. The bill · 6. Pay · 7. The receipt.

Look for `# NEW 31` and `# CHANGED 31` in [`code/cafe.py`](code/cafe.py).

The same lines again and again? Write them **once** in a function — then call it.

| part | what we add | how |
|---|---|---|
| 0. Tools (new!) | `print_line()` — written once, called 4 times | `def` + `()` |
| 0. Tools | `percent_of(amount, percent)` | parameters + `return` |
| 0. Tools | `ask_yes(question)` | a docstring |

**The new lines:**

```python
# 0. Tools
# A function = a named block of code. "def" makes it, name() runs it.
def print_line():                              # NEW 31: write it once ...
    print("-" * 30)

def percent_of(amount, percent):               # NEW 31: input in (parameters) ...
    return amount * percent / 100              # ... the result out (return)

def ask_yes(question):                         # NEW 31
    """Ask a yes/no question. Return True for yes."""
    return input(question).strip().lower() == "yes"

# 3. Hello
has_card = ask_yes("Do you have a Capsule card? (yes/no): ")   # CHANGED 31: ... then call it

# 5. The bill
if total >= 200:                               # the discount has rules now
    discount = percent_of(total, discount_percent)   # CHANGED 31
elif has_card:
    discount = percent_of(total, card_percent)       # CHANGED 31
else:
    discount = 0

# 7. The receipt
print_line()                                   # CHANGED 31

print_line()                                   # CHANGED 31

print_line()                                   # CHANGED 31

print_line()                                   # CHANGED 31
```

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
Today's special: Hot Chocolate 75 EGP
Spend 200 EGP or more: 10% off!
Capsule card: 5% off

Your name (Enter to skip): sara
Hi Sara - what would you like?
Do you have a Capsule card? (yes/no): yes
Add: tea, latte, cake, cookie, special - or: 2 latte, cart, undo, done
Add: 2 tea
  + 2 tea
Add: latte
  + 1 latte
Add: special
  + 1 special
Add: done
Total: 175 EGP
To pay: 166.25 EGP
You pay: 300

------------------------------
Order for Sara
Your order: latte, special, tea, tea
Tea x2 = 40 EGP
Latte x1 = 60 EGP
Hot Chocolate x1 = 75 EGP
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
------------------------------
Thank you, Sara! See you soon :)
```
<!-- run:end -->

> **Next episode (32):** default values and keyword arguments.

## Files

| file | what is it |
|---|---|
| [`slides.pdf`](slides.pdf) | the episode slides |
| [`code/cafe.py`](code/cafe.py) | **Capsule Café** — the file at the end of this episode |
| [`code/`](code) | every example from the episode — run and change them |

---

[← Episode 30](../../phase-3-data-structures/episode-30-project-capsule-cafe-v0-3) · [Phase 4](../README.md) · [Course home](../../README.md)
