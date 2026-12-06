# Episode 38 · Errors and Tracebacks

**Every error message you met so far — and how to read them fast**

## What you will learn

- Errors are messages, not failures
- Anatomy of a traceback
- The error zoo
- Quick examples
- A strategy for any error
- Print debugging
- Logic errors: No message
- How does the café crash?

## Capsule Café — this episode

> **Joining here?** You don't need the old episodes: take the [`cafe.py` of episode 37](../../phase-4-functions/episode-37-project-capsule-cafe-v0-4/code/cafe_v0_4.py) (**v0.4**: 205 lines) — start reading at `main()`.

Look for `# NEW 38` and `# CHANGED 38` in [`cafe.py`](code/cafe.py).

Errors are messages, not failures. Break the café on purpose — and read what Python says.

| part | what we add | how |
|---|---|---|
| Settings | a `DEBUG` switch: `True` = show the values | a CAPITAL name = a setting |
| `make_bill()` | print the values while we look for a bug | print debugging |

**The new lines:**

```python
# Settings
DEBUG = False                # NEW 38: True = print the values while we look for a bug

# The café, part by part
def make_bill(cart, has_card):
    """Do the math. Return a dict with every number of the bill."""
    total = cart_total(cart)
    discount = discount_for(total, has_card)
    if DEBUG:                                  # NEW 38: print debugging
        print("DEBUG:", cart, total, discount)
    print(f"Total: {total} EGP")
    print(f"To pay: {total - discount:.2f} EGP")
    return {
        "total": total,
        "discount": discount,
        "to_pay": total - discount,
        "stars": total // star_price,                     # how many 50s fit?
        "next_star": star_price - total % star_price,     # how much more for the next star
        "free_cookie": total >= 200 or has_card,
    }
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
Cheapest: Tea (20 EGP)
Today's special: Hot Chocolate 75 EGP
Spend 200 EGP or more: 10% off!
Capsule card: 5% off

Your name (Enter to skip): sara
Hi Sara - what would you like?
Do you have a Capsule card? (yes/no): yes
Add: tea, latte, cake, cookie, special - or: 2 latte, cart, undo, done
Add: 2 tea
  + tea, tea
Add: latte
  + latte
Add: cake
  + cake
Add: special
  + special
Add: done
Total: 260 EGP
To pay: 234.00 EGP
You pay: 300

------------------------------
Order for Sara
Your order: Cake, Latte, Special, Tea, Tea
Cake x1 = 85 EGP
Hot Chocolate x1 = 75 EGP
Latte x1 = 60 EGP
Tea x2 = 40 EGP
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
==============================
Thank you, Sara! See you soon :)
```
<!-- run:end -->

**Break it:** type `abc` when it asks *You pay*. Read the traceback from the **bottom**: `ValueError` ← `float()` in `pay()` ← called by `main()`. (Episode 39 fixes it.) Then set `DEBUG = True` and run again.

> **Next episode (39):** `try` / `except` — the café catches the error and asks again.

## Files

| file | what is it |
|---|---|
| [`slides.pdf`](slides.pdf) | the episode slides |
| [`code/cafe.py`](code/cafe.py) | **Capsule Café** — the file at the end of this episode |
| [`code/`](code) | every example from the episode — run and change them |

---

[← Episode 37](../../phase-4-functions/episode-37-project-capsule-cafe-v0-4) · [Phase 5](../README.md) · [Course home](../../README.md)
