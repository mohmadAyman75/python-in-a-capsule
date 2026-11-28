# Episode 27 · Dictionaries

**Look things up by name, not by position**

## What you will learn

- The problem with many lists
- A dictionary
- Add, change, delete
- Safe lookup: get()
- Keys and values
- National ID: The governorate
- What can be a key?
- Classic pattern: Counting

## Capsule Café — this episode

> **Joining here?** You don't need the old episodes: take the [`cafe.py` of episode 26](../episode-26-sets/code/cafe.py) (151 lines) — its parts: 1. The sign · 2. The menu · 3. Hello · 4. The order · 5. The bill · 6. Pay · 7. The receipt.

Look for `# NEW 27` and `# CHANGED 27` (and `# REMOVED 27`) in [`code/cafe.py`](code/cafe.py).

3 price variables + 2 lists + 1 set … all say the same thing. **One dict** says it better: look up by name, not by position.

| part | what we add | how |
|---|---|---|
| 2. The menu | ONE dict: name → price | `menu = {"tea": 20, ...}` |
| 2. / 5. | prices by name | `menu["latte"]` |
| 4. The order | is it on the menu? | `in menu` (checks the keys) |
| 4. The order | count the order into a cart | `cart.get(item, 0) + 1` |

**The new lines:**

```python
# 2. The menu
menu = {"tea": 20, "latte": 60, "cake": 85, "special": 75}     # CHANGED 27: ONE dict: name -> price

# REMOVED 27: special_price - it lives in the menu dict now: menu["special"]

menu_prices = [menu["tea"], menu["latte"], menu["cake"]]     # CHANGED 27: look up by NAME, not by position
# REMOVED 27: menu_words - "in" works on the menu dict too (it checks the keys)

print(f"Today's special: {special} {menu['special']} EGP")   # CHANGED 27

# 4. The order
while True:                                    # forever ... until break
    item = input("Add (tea, latte, cake, special, undo or done): ").strip().lower()
    if item == "done":
        break                                  # leave the loop
    if item == "undo":                         # take out the last item
        if order:                              # an empty list is falsy
            print(f"  - 1 {order.pop()}")      # pop() = take out the last one
        continue
    if item not in menu:                       # CHANGED 27: in = is it a key?
        print("  Not on the menu!")
        continue                               # skip the lines below, ask again
    order.append(item)                         # append() = add at the end
    print(f"  + 1 {item}")

cart = {}                                      # NEW 27: item -> how many
for item in order:                             # NEW 27: the counting pattern
    cart[item] = cart.get(item, 0) + 1         # old count (or 0) + 1
tea_count = cart.get("tea", 0)                 # CHANGED 27: get() with a default - no crash
latte_count = cart.get("latte", 0)             # CHANGED 27
cake_count = cart.get("cake", 0)               # CHANGED 27
special_count = cart.get("special", 0)         # CHANGED 27

# 5. The bill
tea_total = tea_count * menu["tea"]            # CHANGED 27
latte_total = latte_count * menu["latte"]      # CHANGED 27
cake_total = cake_count * menu["cake"]         # CHANGED 27
special_total = special_count * menu["special"]   # CHANGED 27

# 7. The receipt
not_tried = set(menu) - set(order)             # CHANGED 27: set(menu) = a set of the keys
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
Your order: cake, latte, special, tea, tea
Different items: 4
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
Making tea... (4 left)
Making tea... (3 left)
Making latte... (2 left)
Making cake... (1 left)
Making special... (0 left)
Your order still has 5 items
```
<!-- run:end -->

`special_price` and `menu_words` are gone — the `# REMOVED 27` notes say where they went.

> **Next episode (28):** loop over dicts — the menu, the bill and the receipt in 1 loop each.

## Files

| file | what is it |
|---|---|
| [`slides.pdf`](slides.pdf) | the episode slides |
| [`code/cafe.py`](code/cafe.py) | **Capsule Café** — the file at the end of this episode |
| [`code/`](code) | every example from the episode — run and change them |

---

[← Episode 26](../../phase-3-data-structures/episode-26-sets) · [Phase 3](../README.md) · [Course home](../../README.md)
