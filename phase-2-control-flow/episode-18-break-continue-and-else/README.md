# Episode 18 · break, continue and else

**Take control of your loops — stop early, skip, or finish**

## What you will learn

- break: Stop the loop now
- continue: Skip this round
- The picture
- break leaves only one loop
- The loop else
- while True + break
- Example: Password checker
- Capsule Café: Smarter order loop

## Capsule Café — this episode

> **Joining here?** You don't need the old episodes: take the [`cafe.py` of episode 17](../episode-17-for-loops-and-range/code/cafe.py) (141 lines) — its parts: 1. The sign · 2. The menu · 3. Hello · 4. The order · 5. The bill · 6. Pay · 7. The receipt.

Look for `# NEW 18` and `# CHANGED 18` in [`code/cafe.py`](code/cafe.py).

Take control of the loop: stop early, skip a round, or know it finished.

| part | what we add | how |
|---|---|---|
| 4. The order | add items one by one until `done` | `while True` · `break` · `continue` · `match` |
| 5. The bill | a coupon code with 3 tries | `for` · `break` · the loop `else` |

**The new lines:**

```python
# 4. The order
# CHANGED 18: add items one by one, like the buttons of a real cashier
tea_count = 0
latte_count = 0
cake_count = 0
special_count = 0
while True:                                    # forever ... until break
    item = input("Add (tea, latte, cake, special or done): ").strip().lower()
    if item == "done":
        break                                  # leave the loop
    match item:
        case "tea":
            tea_count += 1
        case "latte":
            latte_count += 1
        case "cake":
            cake_count += 1
        case "special":
            special_count += 1
        case _:
            print("  Not on the menu!")
            continue                           # skip the line below, ask again
    print(f"  + 1 {item}")

# 5. The bill
coupon_percent = 0                             # NEW 18: 3 tries for a coupon
for attempt in range(3):                       # NEW 18
    code = input("Coupon code (Enter = none): ").strip().upper()
    if not code:
        break                                  # no coupon -> stop asking
    if code == "CAPSULE5":
        coupon_percent = 5
        print("Coupon OK: 5% more off!")
        break                                  # found it -> stop asking
    print("Wrong code")
else:                                          # no break = 3 wrong codes
    print("No more tries")

discount = discount + total * coupon_percent / 100   # NEW 18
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

Your name (Enter to skip): sara
Hi Sara - what would you like?
Do you have a Capsule card? (yes/no): yes
Add (tea, latte, cake, special or done): tea
  + 1 tea
Add (tea, latte, cake, special or done): tea
  + 1 tea
Add (tea, latte, cake, special or done): latte
  + 1 latte
Add (tea, latte, cake, special or done): pizza
  Not on the menu!
Add (tea, latte, cake, special or done): cake
  + 1 cake
Add (tea, latte, cake, special or done): special
  + 1 special
Add (tea, latte, cake, special or done): done
Latte size? (S/M/L): L
Coupon code (Enter = none): abc
Wrong code
Coupon code (Enter = none): capsule5
Coupon OK: 5% more off!
Total: 260 EGP
To pay: 221.00 EGP
You pay: 300

------------------------------
Order for Sara
Tea x2 = 40 EGP
Latte (L) x1 = 60 EGP
Cake x1 = 85 EGP
Spanish Latte x1 = 75 EGP
------------------------------
Total: 260 EGP
Discount: 39.00 EGP
To pay: 221.00 EGP
Paid: 300.00 EGP
Change: 79.00 EGP
------------------------------
You got 5 stars
Stars card: [x] [x] [x] [x] [x] [ ] [ ] [ ] [ ] [ ]
Spend 40 EGP more for 1 more star
+ a FREE cookie for you!
You are a VIP :)
------------------------------
Thank you, Sara! See you soon :)
Your order is ready in 3
Your order is ready in 2
Your order is ready in 1
Your order is ready. Enjoy :)
```
<!-- run:end -->

**Try it:** type 3 wrong coupon codes — the loop `else` runs: *No more tries*.

> **Next episode (19):** loops inside loops — the stars card in 2 rows.

## Files

| file | what is it |
|---|---|
| [`slides.pdf`](slides.pdf) | the episode slides |
| [`code/cafe.py`](code/cafe.py) | **Capsule Café** — the file at the end of this episode |
| [`code/`](code) | every example from the episode — run and change them |

---

[← Episode 17](../../phase-2-control-flow/episode-17-for-loops-and-range) · [Phase 2](../README.md) · [Course home](../../README.md)
