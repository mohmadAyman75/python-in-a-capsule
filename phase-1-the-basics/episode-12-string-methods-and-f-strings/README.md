# Episode 12 · String Methods and f-strings

**Clean, search, split and format text like a pro**

## What you will learn

- What is a method?
- Changing case
- Cleaning text
- Searching in text
- split and join
- f-strings: The best way to print
- Formatting numbers and columns
- Example: Email → name

## Capsule Café — this episode

> Open **your `cafe.py` from [episode 11](../episode-11-strings-indexing-and-slicing/code/cafe.py)** and keep going.
> Same file. This time we **change** old lines to make them better. Look for `# CHANGED 12` in [`code/cafe.py`](code/cafe.py).

| part | what we change | how |
|---|---|---|
| 1. The sign | put the title in the middle | `f"{welcome:^30}"` |
| 3. Hello | clean what the user types | `.strip()` · `.title()` · `.lower()` · `.replace()` |
| 7. The receipt | every line becomes an f-string | `{tea_count}` · `{change:.2f}` |

**Clean the input** — the user types anything, we fix it:

```python
name = input("Your name: ").strip().title()          # CHANGED 12: "  sara " -> "Sara"
has_card = input("Do you have a Capsule card? (yes/no): ").strip().lower() == "yes"   # CHANGED 12: "YES" works too
phone = input("Phone number: ").replace(" ", "")   # CHANGED 12: "010 1234 5678" works too
```

**The receipt — before and after:**

```python
print("Tea x" + str(tea_count))                  # before: + and str()
print(f"Tea x{tea_count} = {tea_total} EGP")     # after:  one f-string

print("Change:", round(change, 2), "EGP")        # before: round()
print(f"Change: {change:.2f} EGP")               # after:  .2f = 2 numbers after the dot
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

Your name:   sara ahmed
Hi Sara Ahmed - what would you like?
Do you have a Capsule card? (yes/no): YES
Phone number: 010 1234 5678
Phone OK: True
How many tea? 2
How many latte? 1
How many cake? 1
Total: 185 EGP
To pay: 166.50 EGP
You pay: 200

------------------------------
Order #678  -  Sara Ahmed
Phone: 010*****678
On your cup: S
Tea x2 = 40 EGP
Latte x1 = 60 EGP
Cake x1 = 85 EGP
------------------------------
Total: 185 EGP
Discount: 18.50 EGP
To pay: 166.50 EGP
Paid: 200.00 EGP
Enough money: True
Change: 33.50 EGP
------------------------------
Stars: 3
Spend 15 EGP more for 1 more star
Free cookie: True
VIP: False
------------------------------
Thank you, Sara Ahmed! See you soon :)
```
<!-- run:end -->

> **Next episode (13):** the phase project — today's special, split the bill, and **Capsule Café v0.1**.

## Files

| file | what is it |
|---|---|
| [`slides.pdf`](slides.pdf) | the episode slides |
| [`code/cafe.py`](code/cafe.py) | **Capsule Café** — the file at the end of this episode |
| [`code/`](code) | every example from the episode — run and change them |

---

[← Episode 11](../../phase-1-the-basics/episode-11-strings-indexing-and-slicing) · [Phase 1](../README.md) · [Course home](../../README.md)
