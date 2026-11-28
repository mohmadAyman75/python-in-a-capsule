# Episode 26 · Sets

**No duplicates — and super fast checks**

## What you will learn

- What is a set?
- Add and remove
- Set math
- Remove duplicates
- The empty set trap
- Capsule Café: Loyal customers

## Capsule Café — this episode

> **Joining here?** You don't need the old episodes: take the [`cafe.py` of episode 25](../episode-25-tuples/code/cafe.py) (146 lines) — its parts: 1. The sign · 2. The menu · 3. Hello · 4. The order · 5. The bill · 6. Pay · 7. The receipt.

Look for `# NEW 26` and `# CHANGED 26` in [`code/cafe.py`](code/cafe.py).

A **set** keeps each value once — and checks `in` super fast.

| part | what we add | how |
|---|---|---|
| 2. The menu | the menu words, each once | `{"tea", "latte", ...}` |
| 4. The order | is it on the menu? | `in` on a set |
| 7. The receipt | how many different items | `set(order)` |
| 7. The receipt | what you didn't try yet | `menu_words - set(order)` |

**The new lines:**

```python
# 2. The menu
menu_words = {"tea", "latte", "cake", "special"}       # NEW 26: a set - each word once, fast "in"

# 4. The order
while True:                                    # forever ... until break
    item = input("Add (tea, latte, cake, special, undo or done): ").strip().lower()
    if item == "done":
        break                                  # leave the loop
    if item == "undo":                         # take out the last item
        if order:                              # an empty list is falsy
            print(f"  - 1 {order.pop()}")      # pop() = take out the last one
        continue
    if item not in menu_words:                 # CHANGED 26: "in" on a set is super fast
        print("  Not on the menu!")
        continue                               # skip the lines below, ask again
    order.append(item)                         # append() = add at the end
    print(f"  + 1 {item}")

# 7. The receipt
print("Different items:", len(set(order)))      # NEW 26: set() keeps each item once

not_tried = menu_words - set(order)            # NEW 26: on the menu, not in your order
if not_tried:                                  # NEW 26: an empty set is falsy
    print("Try next time:", ", ".join(sorted(not_tried)))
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
Cheapest: Tea (20 EGP)
Today's special: Hot Chocolate 75 EGP
Spend 200 EGP or more: 10% off!
Capsule card: 5% off

Your name (Enter to skip): sara
Hi Sara - what would you like?
Do you have a Capsule card? (yes/no): yes
Add (tea, latte, cake, special, undo or done): tea
  + 1 tea
Add (tea, latte, cake, special, undo or done): tea
  + 1 tea
Add (tea, latte, cake, special, undo or done): latte
  + 1 latte
Add (tea, latte, cake, special, undo or done): special
  + 1 special
Add (tea, latte, cake, special, undo or done): done
Total: 175 EGP
To pay: 166.25 EGP
You pay: 300

------------------------------
Order for Sara
Your order: latte, special, tea, tea
Different items: 3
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
Try next time: cake
------------------------------
Thank you, Sara! See you soon :)
Making tea... (3 left)
Making tea... (2 left)
Making latte... (1 left)
Making special... (0 left)
Your order still has 4 items
```
<!-- run:end -->

> **Next episode (27):** dictionaries — ONE dict instead of 3 prices, 2 lists and a set.

## Files

| file | what is it |
|---|---|
| [`slides.pdf`](slides.pdf) | the episode slides |
| [`code/cafe.py`](code/cafe.py) | **Capsule Café** — the file at the end of this episode |
| [`code/`](code) | every example from the episode — run and change them |

---

[← Episode 25](../../phase-3-data-structures/episode-25-tuples) · [Phase 3](../README.md) · [Course home](../../README.md)
