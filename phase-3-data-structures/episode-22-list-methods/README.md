# Episode 22 · List Methods

**Add, remove, find and sort items**

## What you will learn

- Add at the end: append
- insert and extend
- Removing items
- Finding items
- Sorting
- The None trap
- Example: To-do list
- Capsule Café: The cart

## Capsule Café — this episode

> **Joining here?** You don't need the old episodes: take the [`cafe.py` of episode 21](../episode-21-lists/code/cafe.py) (135 lines) — its parts: 1. The sign · 2. The menu · 3. Hello · 4. The order · 5. The bill · 6. Pay · 7. The receipt.

Look for `# NEW 22` and `# CHANGED 22` in [`code/cafe.py`](code/cafe.py).

The 4 counters leave the loop: **one list** remembers every item, in order.

| part | what we add | how |
|---|---|---|
| 4. The order | every item goes into ONE list | `order = []` · `append()` |
| 4. The order | `undo` takes out the last item | `pop()` |
| 4. The order | how many of each? | `count()` |

**The new lines:**

```python
# 4. The order
order = []                                     # CHANGED 22: ONE list instead of 4 counters
while True:                                    # forever ... until break
    item = input("Add (tea, latte, cake, special, undo or done): ").strip().lower()   # CHANGED 22
    if item == "done":
        break                                  # leave the loop
    if item == "undo":                         # take out the last item
        if order:                              # an empty list is falsy
            print(f"  - 1 {order.pop()}")      # pop() = take out the last one
        continue
    if item not in ["tea", "latte", "cake", "special"]:
        print("  Not on the menu!")
        continue                               # skip the lines below, ask again
    order.append(item)                         # append() = add at the end
    print(f"  + 1 {item}")

tea_count = order.count("tea")                 # NEW 22: count() = how many times
latte_count = order.count("latte")             # NEW 22
cake_count = order.count("cake")               # NEW 22
special_count = order.count("special")         # NEW 22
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
Add (tea, latte, cake, special, undo or done): pizza
  Not on the menu!
Add (tea, latte, cake, special, undo or done): cake
  + 1 cake
Add (tea, latte, cake, special, undo or done): undo
  - 1 cake
Add (tea, latte, cake, special, undo or done): cake
  + 1 cake
Add (tea, latte, cake, special, undo or done): special
  + 1 special
Add (tea, latte, cake, special, undo or done): done
Total: 260 EGP
To pay: 234.00 EGP
You pay: 300

------------------------------
Order for Sara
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
------------------------------
Thank you, Sara! See you soon :)
```
<!-- run:end -->

**Try it:** type `undo` before you add anything — nothing breaks: `if order:` (an empty list is falsy).

> **Next episode (23):** a copy of the order for the kitchen — and the alias trap.

## Files

| file | what is it |
|---|---|
| [`slides.pdf`](slides.pdf) | the episode slides |
| [`code/cafe.py`](code/cafe.py) | **Capsule Café** — the file at the end of this episode |
| [`code/`](code) | every example from the episode — run and change them |

---

[← Episode 21](../../phase-3-data-structures/episode-21-lists) · [Phase 3](../README.md) · [Course home](../../README.md)
