# Episode 30 · Project: Capsule Café v0.3

**Phase 3 project — a real menu, a real cart, a real receipt**

> **Capsule Café v0.3** is finished in this episode: a real menu (a dict), a real order (a list), a real cart (a dict) — and a clean-up.


## What you will learn

- What’s new in v0.3
- Add cookie in one line
- "2 latte" and "cart"
- Clean up + what we used in phase 3
- Assignment 3

## Capsule Café — this episode

> **Joining here?** You don't need the old episodes: take the [`cafe.py` of episode 29](../episode-29-comprehensions/code/cafe.py) (134 lines) — its parts: 1. The sign · 2. The menu · 3. Hello · 4. The order · 5. The bill · 6. Pay · 7. The receipt.

Look for `# NEW 30` and `# CHANGED 30` (and `# REMOVED 30`) in [`code/cafe_v0_3.py`](code/cafe_v0_3.py).

The power of the dict: add **cookie** to the menu in **one** line — the menu, the order check, the bill and the receipt all know it. Then the **clean-up**: the cheapest item, *under 50*, *different items*, *try next time* and the kitchen were practice.

| part | what we add | how |
|---|---|---|
| 2. The menu | + cookie | 1 line in the dict |
| 4. The order | the order line writes itself from the menu | `", ".join(menu)` |
| 4. The order | `2 latte` → 2 lattes · `cart` shows the cart so far | `split()` · `extend()` |
| 7. The receipt | only the names that are different | `labels.get(item, item.title())` |
| everywhere | clean up the practice parts | `# REMOVED 30` notes |

**The new lines:**

```python
# 2. The menu
menu = {"tea": 20, "latte": 60, "cake": 85, "cookie": 30, "special": 75}   # CHANGED 30: + cookie in ONE place

# REMOVED 30: cheapest_price, cheapest_name, budget - practice for episodes 24-29, the menu is clear without them

# 4. The order
print("Add:", ", ".join(menu), "- or: 2 latte, cart, undo, done")   # NEW 30: the menu writes this line
while True:                                    # forever ... until break
    item = input("Add: ").strip().lower()      # CHANGED 30
    if item == "done":
        break                                  # leave the loop
    if item == "undo":                         # take out the last item
        if order:                              # an empty list is falsy
            print(f"  - 1 {order.pop()}")      # pop() = take out the last one
        continue
    if item == "cart":                         # NEW 30: show the cart so far
        for thing in menu:
            if thing in order:
                print(f"  {order.count(thing)} x {thing}")
        continue
    how_many = 1                               # NEW 30: "2 latte" -> 2 lattes
    parts = item.split()                       # "2 latte" -> ["2", "latte"]
    if len(parts) == 2 and parts[0].isdigit():
        how_many, item = int(parts[0]), parts[1]
    if item not in menu:                       # in = is it a key?
        print("  Not on the menu!")
        continue                               # skip the lines below, ask again
    order.extend([item] * how_many)            # CHANGED 30: extend() adds many at once
    print(f"  + {how_many} {item}")

# 7. The receipt
# REMOVED 30: the different items line (set, order) - practice for episode 26
labels = {"special": special}                  # CHANGED 30: only the names that are different
for item, count in cart.items():               # only what you ordered - no "x0"
    print(f"{labels.get(item, item.title())} x{count} = {menu[item] * count} EGP")   # CHANGED 30

# REMOVED 30: not_tried - practice for sets in episode 26

# REMOVED 30: the kitchen (kitchen, order copy) - practice for copies in episode 23
```

**Phase 3 in the café** — what stays and what was practice:

| episode | idea | in the café |
|---|---|---|
| 21–22 | lists, `append`, `pop`, `count` | the order list, undo — **stay** |
| 23 | a real copy | the kitchen — practice |
| 24 | `enumerate`, `zip`, `min`, `sorted` | numbered menu, your order A → Z — **stay** · cheapest — practice |
| 25 | tuples, unpacking | hours, specials — **stay** |
| 26 | sets | different items, try next time — practice |
| 27–28 | dicts, `get`, `items()` | menu, cart, bill, receipt — **stay** |
| 29 | comprehensions | cart and total in 1 line — **stay** · under 50 — practice |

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
Add: cookie
  + 1 cookie
Add: cart
  2 x tea
  1 x latte
  1 x cookie
Add: special
  + 1 special
Add: done
Total: 205 EGP
To pay: 184.50 EGP
You pay: 300

------------------------------
Order for Sara
Your order: cookie, latte, special, tea, tea
Tea x2 = 40 EGP
Latte x1 = 60 EGP
Cookie x1 = 30 EGP
Hot Chocolate x1 = 75 EGP
------------------------------
Total: 205 EGP
Discount: 20.50 EGP
To pay: 184.50 EGP
Paid: 300.00 EGP
Change: 115.50 EGP
------------------------------
You got 4 stars
Spend 45 EGP more for 1 more star
+ a FREE cookie for you!
------------------------------
Thank you, Sara! See you soon :)
```
<!-- run:end -->

> **Next episode (31):** functions — write a piece of code once, use it everywhere.

## Files

| file | what is it |
|---|---|
| [`slides.pdf`](slides.pdf) | the episode slides |
| [`code/cafe_v0_3.py`](code/cafe_v0_3.py) | **Capsule Café v0.3** — the end of phase 3 (it is your `cafe.py`) |
| [`code/`](code) | every example from the episode — run and change them |
| [`assignment.pdf`](assignment.pdf) | **the phase assignment** — 15 questions, 5 outputs, 10 projects |
| [`assignment_solutions.py`](assignment_solutions.py) | solutions for the 10 projects |

---

[← Episode 29](../../phase-3-data-structures/episode-29-comprehensions) · [Phase 3](../README.md) · [Course home](../../README.md)
