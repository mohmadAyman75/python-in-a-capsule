# Episode 15 · Nested if and match-case

**Decisions inside decisions — and a cleaner way to pick from a menu**

## What you will learn

- Nested if
- Don’t go too deep
- Truthy and falsy
- match - case
- Many values in one case
- One-line if
- Example: Delivery fee
- Capsule Café: The menu

## Capsule Café — this episode

> **Joining here?** You don't need the old episodes: take the [`cafe.py` of episode 14](../episode-14-if-elif-else/code/cafe.py) (112 lines) — its parts: 1. The sign · 2. The menu · 3. Hello · 4. The order · 5. The bill · 6. Pay · 7. The receipt.

Look for `# NEW 15` and `# CHANGED 15` in [`code/cafe.py`](code/cafe.py).

Decisions inside decisions — and a cleaner way to pick from many options.

| part | what we add | how |
|---|---|---|
| 3. Hello | skip your name → *Guest* | truthy / falsy: `if not name:` |
| 4. The order | latte size: S, M or L | `match` · `case "S" \| "SMALL":` |
| 4. The order | a Capsule card gets L for free | an `if` inside an `if` |
| 7. The receipt | "1 star" or "5 stars" | a one-line if |

**The new lines:**

```python
# 3. Hello
name = input("Your name (Enter to skip): ").strip().title()   # CHANGED 15
if not name:                                   # NEW 15: empty text "" is falsy
    name = "Guest"

# 4. The order
size = "M"                                     # NEW 15: medium is the normal size
if latte_count:                                # NEW 15: 0 is falsy -> no question
    size = input("Latte size? (S/M/L): ").strip().upper()
    match size:
        case "S" | "SMALL":
            size = "S"
            latte_price = latte_price - 10
        case "L" | "LARGE":
            size = "L"
            if not has_card:                   # an if inside an if: a card gets L for free
                latte_price = latte_price + 15
        case _:                                # anything else -> medium
            size = "M"

# 7. The receipt
if latte_count > 0:
    print(f"Latte ({size}) x{latte_count} = {latte_total} EGP")   # CHANGED 15

star_word = "star" if stars == 1 else "stars"   # NEW 15: a one-line if
print(f"You got {stars} {star_word}")           # CHANGED 15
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

Your name (Enter to skip):
Hi Guest - what would you like?
Do you have a Capsule card? (yes/no): yes
How many tea? 2
How many latte? 1
How many cake? 1
How many Spanish Latte? 1
Latte size? (S/M/L): large
Total: 260 EGP
To pay: 234.00 EGP
You pay: 300

------------------------------
Order for Guest
Tea x2 = 40 EGP
Latte (L) x1 = 60 EGP
Cake x1 = 85 EGP
Spanish Latte x1 = 75 EGP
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
You are a VIP :)
------------------------------
Thank you, Guest! See you soon :)
```
<!-- run:end -->

**Try it:** order 0 latte — the size question never comes. `0` is falsy.

> **Next episode (16):** `while` — ask again until the answer is right.

## Files

| file | what is it |
|---|---|
| [`slides.pdf`](slides.pdf) | the episode slides |
| [`code/cafe.py`](code/cafe.py) | **Capsule Café** — the file at the end of this episode |
| [`code/`](code) | every example from the episode — run and change them |

---

[← Episode 14](../../phase-2-control-flow/episode-14-if-elif-else) · [Phase 2](../README.md) · [Course home](../../README.md)
