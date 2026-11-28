# Episode 33 · \*args and \*\*kwargs

**Functions that accept any number of arguments**

## What you will learn

- \*args: Any number of values
- \*\*kwargs: Any named values
- The order of parameters
- The stars work backwards too
- Capsule Café: Flexible orders

## Capsule Café — this episode

> **Joining here?** You don't need the old episodes: take the [`cafe.py` of episode 32](../episode-32-parameters-default-and-keyword/code/cafe.py) (145 lines) — its parts: 0. Tools · 1. The sign · 2. The menu · 3. Hello · 4. The order · 5. The bill · 6. Pay · 7. The receipt.

Look for `# NEW 33` and `# CHANGED 33` in [`code/cafe.py`](code/cafe.py).

Functions that take **any number** of values.

| part | what we add | how |
|---|---|---|
| 0. Tools | `add_items(order, *items)` | `*args` = a tuple |
| 4. The order | `combo` = latte + cake in 1 word | `add_items(order, "latte", "cake")` |
| 4. The order | `2 latte` → spread the list into items | `*` in a call |
| 0. Tools | `show_info(**info)` | `**kwargs` = a dict |
| 7. The receipt | the header: name, card, items | `show_info(name=..., card=...)` |

**The new lines:**

```python
# 0. Tools
def add_items(order, *items):                  # NEW 33: *items = any number of items
    """Add every item to the order list."""
    for item in items:                         # items is a tuple
        order.append(item)
    print(f"  + {', '.join(items)}")

def show_info(**info):                         # NEW 33: **info = any named values
    """Print every name: value pair on its own line."""
    for key, value in info.items():            # info is a dict
        print(f"{key.title()}: {value}")

# 4. The order
print("Add:", ", ".join(menu), "- or: 2 latte, combo, cart, undo, done")   # CHANGED 33
while True:                                    # forever ... until break
    item = input("Add: ").strip().lower()
    if item == "done":
        break                                  # leave the loop
    if item == "undo":                         # take out the last item
        if order:                              # an empty list is falsy
            print(f"  - 1 {order.pop()}")      # pop() = take out the last one
        continue
    if item == "combo":                        # NEW 33: latte + cake in 1 word
        add_items(order, "latte", "cake")
        continue
    if item == "cart":                         # show the cart so far
        for thing in menu:
            if thing in order:
                print(f"  {order.count(thing)} x {thing}")
        continue
    how_many = 1                               # "2 latte" -> 2 lattes
    parts = item.split()                       # "2 latte" -> ["2", "latte"]
    if len(parts) == 2 and parts[0].isdigit():
        how_many, item = int(parts[0]), parts[1]
    if item not in menu:                       # in = is it a key?
        print("  Not on the menu!")
        continue                               # skip the lines below, ask again
    add_items(order, *([item] * how_many))     # CHANGED 33: * spreads the list into items

# 7. The receipt
show_info(name=name, card=has_card, items=len(order))   # CHANGED 33: named values -> a dict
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
Add: tea, latte, cake, cookie, special - or: 2 latte, combo, cart, undo, done
Add: 2 tea
  + tea, tea
Add: combo
  + latte, cake
Add: special
  + special
Add: done
Total: 260 EGP
To pay: 234.00 EGP
You pay: 300

------------------------------
Name: Sara
Card: True
Items: 5
Your order: cake, latte, special, tea, tea
Tea x2 = 40 EGP
Latte x1 = 60 EGP
Cake x1 = 85 EGP
Hot Chocolate x1 = 75 EGP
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

> **Next episode (34):** scope — data goes in with parameters and comes out with return.

## Files

| file | what is it |
|---|---|
| [`slides.pdf`](slides.pdf) | the episode slides |
| [`code/cafe.py`](code/cafe.py) | **Capsule Café** — the file at the end of this episode |
| [`code/`](code) | every example from the episode — run and change them |

---

[← Episode 32](../../phase-4-functions/episode-32-parameters-default-and-keyword) · [Phase 4](../README.md) · [Course home](../../README.md)
