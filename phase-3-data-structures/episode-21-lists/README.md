# Episode 21 · Lists

**Keep many values in one variable — in order**

## What you will learn

- Why lists?
- A list is a row of boxes
- Indexing and slicing
- What can go inside?
- Lists are mutable
- Loop over a list
- Build a list from input
- Text → list

## Capsule Café — this episode

> **Joining here?** You don't need the old episodes: take the [`cafe.py` of episode 20](../../phase-2-control-flow/episode-20-project-guess-game-and-cafe-v0-2/code/cafe_v0_2.py) (**v0.2**, 141 lines) — its parts: 1. The sign · 2. The menu · 3. Hello · 4. The order · 5. The bill · 6. Pay · 7. The receipt.

Look for `# NEW 21` and `# CHANGED 21` in [`code/cafe.py`](code/cafe.py).

One variable for every item? ✗ — a **list** keeps many values in **one** variable, in order.

| part | what we add | how |
|---|---|---|
| 2. The menu | today's special is picked from a list | `specials = [...]` · `random.choice()` |
| 2. The menu | 2 lists (names, prices) → 1 loop prints the menu | `for i in range(len(menu_names)):` |

**The new lines:**

```python
# 2. The menu
specials = ["Spanish Latte", "Hot Chocolate", "Mango Juice"]    # NEW 21: a list = many values in 1 variable
special = random.choice(specials)                               # CHANGED 21: pick 1 from the list

menu_names = ["Tea", "Latte", "Cake"]                  # NEW 21: one list for the names ...
menu_prices = [tea_price, latte_price, cake_price]     # NEW 21: ... and one for the prices

for i in range(len(menu_names)):                       # CHANGED 21: 1 loop prints the whole menu
    print(menu_names[i], menu_prices[i], "EGP", sep="\t")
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
Add (tea, latte, cake, special or done): tea
  + 1 tea
Add (tea, latte, cake, special or done): tea
  + 1 tea
Add (tea, latte, cake, special or done): latte
  + 1 latte
Add (tea, latte, cake, special or done): cake
  + 1 cake
Add (tea, latte, cake, special or done): special
  + 1 special
Add (tea, latte, cake, special or done): done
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

**Try it:** add `"Juice"` to `menu_names` and `35` to `menu_prices` — the loop prints it, no new `print`.

> **Next episode (22):** list methods — the order becomes a list: `append`, `pop`, `count`.

## Files

| file | what is it |
|---|---|
| [`slides.pdf`](slides.pdf) | the episode slides |
| [`code/cafe.py`](code/cafe.py) | **Capsule Café** — the file at the end of this episode |
| [`code/`](code) | every example from the episode — run and change them |

---

[← Episode 20](../../phase-2-control-flow/episode-20-project-guess-game-and-cafe-v0-2) · [Phase 3](../README.md) · [Course home](../../README.md)
