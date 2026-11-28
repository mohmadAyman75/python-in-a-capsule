# Episode 32 · Parameters: Default and Keyword

**Flexible functions with default values and named arguments**

## What you will learn

- Positional arguments
- Keyword arguments
- Default values
- Docstrings
- The mutable default trap
- Capsule Café: A flexible bill()

## Capsule Café — this episode

> **Joining here?** You don't need the old episodes: take the [`cafe.py` of episode 31](../episode-31-functions/code/cafe.py) (143 lines) — its parts: 0. Tools · 1. The sign · 2. The menu · 3. Hello · 4. The order · 5. The bill · 6. Pay · 7. The receipt.

Look for `# NEW 32` and `# CHANGED 32` in [`code/cafe.py`](code/cafe.py).

Functions get more flexible: **default values** and **named arguments**.

| part | what we add | how |
|---|---|---|
| 0. Tools | `print_line(char="-", width=30)` | default values |
| 1. The sign | `print_line("=")` — the same function, another char | a positional argument |
| 7. The receipt | `print_line(char="=")` before *Thank you* | a keyword argument |

**The new lines:**

```python
# 0. Tools
# A function = a named block of code. "def" makes it, name() runs it.
def print_line(char="-", width=30):            # CHANGED 32: default values
    """Print a line: char, width times."""
    print(char * width)

def percent_of(amount, percent):               # CHANGED 32: + a docstring
    """Return percent % of amount: percent_of(200, 10) -> 20.0"""
    return amount * percent / 100              # ... the result out (return)

# 1. The sign
print_line("=")                          # CHANGED 32: the same function, another char

print_line("=")                          # CHANGED 32: the same function, another char

# 7. The receipt
print_line(char="=")                           # CHANGED 32: a keyword argument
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
==============================
Thank you, Sara! See you soon :)
```
<!-- run:end -->

> **Next episode (33):** `*args` and `**kwargs` — a combo, and a receipt header with named values.

## Files

| file | what is it |
|---|---|
| [`slides.pdf`](slides.pdf) | the episode slides |
| [`code/cafe.py`](code/cafe.py) | **Capsule Café** — the file at the end of this episode |
| [`code/`](code) | every example from the episode — run and change them |

---

[← Episode 31](../../phase-4-functions/episode-31-functions) · [Phase 4](../README.md) · [Course home](../../README.md)
