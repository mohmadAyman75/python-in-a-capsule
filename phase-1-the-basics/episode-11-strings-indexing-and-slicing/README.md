# Episode 11 · Strings: Indexing and Slicing

**Reach inside a string — one letter or a whole piece**

## What you will learn

- A string is a sequence
- Indexing
- Negative indexes
- Slicing: A piece of the string
- Slicing shortcuts
- Strings are immutable
- Real example: The national ID
- Real example: Phone numbers

## Capsule Café — this episode

> Open **your `cafe.py` from [episode 10](../episode-10-comparison-and-logic/code/cafe.py)** and keep going.
> Same file — we only add. Look for `# NEW 11` in [`code/cafe.py`](code/cafe.py).

| part | what we add | how |
|---|---|---|
| 3. Hello | ask for the phone number, and check it has 11 digits | `len()` + `==` |
| 3. Hello | order number = the last 3 digits | `phone[-3:]` |
| 3. Hello | hide the middle of the phone | `phone[:3]` + `"*" * 5` + `phone[-3:]` |
| 3. Hello | the letter we write on your cup | `name[0]` |
| 7. The receipt | print them | — |

**The new lines:**

```python
# 3. Hello
phone = input("Phone number: ")                    # NEW 11: like 01012345678
phone_ok = len(phone) == 11                        # NEW 11: Egyptian numbers have 11 digits
print("Phone OK:", phone_ok)                       # NEW 11
order_number = phone[-3:]                          # NEW 11: the last 3 digits
hidden_phone = phone[:3] + "*" * 5 + phone[-3:]    # NEW 11: hide the middle
cup_letter = name[0]                               # NEW 11: the first letter

# 7. The receipt
print("Order #" + order_number)                   # NEW 11
print("Phone: " + hidden_phone)                   # NEW 11
print("On your cup: " + cup_letter)               # NEW 11
```

One string, three ways in: `[0]` one letter · `[:3]` from the start · `[-3:]` from the end.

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
Phone number: 01012345678
Phone OK: True
How many tea? 2
How many latte? 1
How many cake? 1
Total: 185 EGP
To pay: 166.5 EGP
You pay: 200

------------------------------
Order #678
Order for Sara
Phone: 010*****678
On your cup: S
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

> **Next episode (12):** clean what the user types, and a nice receipt with f-strings.

## Files

| file | what is it |
|---|---|
| [`slides.pdf`](slides.pdf) | the episode slides |
| [`code/cafe.py`](code/cafe.py) | **Capsule Café** — the file at the end of this episode |
| [`code/`](code) | every example from the episode — run and change them |

---

[← Episode 10](../../phase-1-the-basics/episode-10-comparison-and-logic) · [Phase 1](../README.md) · [Course home](../../README.md)
