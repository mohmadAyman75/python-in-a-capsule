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

> Open **your `cafe.py` from [episode 17](../episode-17-for-loops-and-range/code/cafe.py)** and keep going.
> Look for `# NEW 18` and `# CHANGED 18` in [`code/cafe.py`](code/cafe.py).

| part | what we add | how |
|---|---|---|
| 2. The menu | a coupon code | `coupon_code = "CAPSULE5"` |
| 4. The order | add items one by one until you type `done` | `while True` · `break` · `continue` · `match` |
| 5. The bill | 3 tries for the coupon | `for` · `break` · the loop `else` |

**The new lines:**

```python
# 4. The order
# CHANGED 18: add items one by one, like the buttons of a real cashier.
tea_count = 0
latte_count = 0
cake_count = 0
special_count = 0
print("Add items: tea, latte, cake or special. Type done to finish.")
while True:                                        # forever ... until break
    item = input("Add: ").strip().lower()
    if item == "done":
        break                                      # leave the loop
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
            continue                               # skip the line below, ask again
    print(f"  + 1 {item}")

# 5. The bill
coupon_percent = 0                                 # NEW 18: no coupon yet
for attempt in range(3):                           # NEW 18: 3 tries
    code = input("Coupon code (Enter = no coupon): ").strip().upper()
    if not code:
        break                                      # no coupon -> stop asking
    if code == coupon_code:
        coupon_percent = 5
        print("Coupon OK: 5% more off!")
        break                                      # found it -> stop asking
    print("Wrong code")
else:                                              # runs only if we never hit break
    print("No more tries")
```

`break` = leave the loop · `continue` = skip to the next round · loop `else` = the loop ended **without** `break`.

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
Phone number: 01012345678
Phone OK: True
Add items: tea, latte, cake or special. Type done to finish.
Add: tea
  + 1 tea
Add: tea
  + 1 tea
Add: latte
  + 1 latte
Add: pizza
  Not on the menu!
Add: cake
  + 1 cake
Add: special
  + 1 special
Add: done
Latte size? (S/M/L): L
Capsule card: LARGE for the price of M!
Coupon code (Enter = no coupon): abc
Wrong code
Coupon code (Enter = no coupon): capsule5
Coupon OK: 5% more off!
Total: 260 EGP
To pay: 221.00 EGP
How many people will pay? 2
Each person pays 110.50 EGP
You pay: 300

------------------------------
Order #678  -  Sara
Phone: 010*****678
On your cup: S
Tea x2 = 40 EGP
Latte (L) x1 = 60 EGP
Cake x1 = 85 EGP
Spanish Latte x1 = 75 EGP
------------------------------
Total: 260 EGP
Discount: 39.00 EGP
To pay: 221.00 EGP
Split: 2 people, 110.50 EGP each
Paid: 300.00 EGP
Enough money: True
Change: 79.00 EGP
------------------------------
You got 5 stars
Stars card: [x] [x] [x] [x] [x] [ ] [ ] [ ] [ ] [ ]
Spend 40 EGP more for 1 more star
Level: Silver
+ a FREE cookie for you!
You are a VIP :)
------------------------------
Thank you, Sara! See you soon :)
Making item 1 of 5...
Making item 2 of 5...
Making item 3 of 5...
Making item 4 of 5...
Making item 5 of 5...
Your order is ready in 3
Your order is ready in 2
Your order is ready in 1
Your order is ready. Enjoy :)
```
<!-- run:end -->

**Try it:** type 3 wrong coupon codes — now the loop `else` runs: *No more tries*.

> **Next episode (19):** loops inside loops — the change in notes, and a stars card with 2 rows.

## Files

| file | what is it |
|---|---|
| [`slides.pdf`](slides.pdf) | the episode slides |
| [`code/cafe.py`](code/cafe.py) | **Capsule Café** — the file at the end of this episode |
| [`code/`](code) | every example from the episode — run and change them |

---

[← Episode 17](../../phase-2-control-flow/episode-17-for-loops-and-range) · [Phase 2](../README.md) · [Course home](../../README.md)
