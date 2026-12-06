# Episode 47 · Project: Capsule Café v0.6

**Phase 6 project — modules, saved orders, a daily report and GitHub**

> **Capsule Café v0.6** is finished in this episode: 5 small files, saved orders, a report — and the café stays open.

## What you will learn

- What’s new in v0.6
- 5 small files
- serve_customer() and the main loop
- What we used in phase 6
- The files it creates
- Ship it to GitHub

## Capsule Café — this episode

> **Joining here?** You don't need the old episodes: take the café files from [episode 46](../episode-46-git-and-github/code) (`tools.py` 32 · `cafe_menu.py` 50 · `order.py` 49 · `storage.py` 41 · `cafe.py` 130 lines) and run `python cafe.py`.

Look for `# CHANGED 47` (and `# REMOVED 47`) in [`code/cafe.py`](code/cafe.py).

**v0.6**: the café **stays open** — many customers, a sales report, then close. The old `main()` becomes `serve_customer()`, and the new `main()` is a loop.

| function | its job | how |
|---|---|---|
| `serve_customer()` | 1 customer: menu → hello → order → bill → pay → receipt → save | the old `main()` |
| `main()` | `[n]ew customer  [r]eport  [q]uit` — until q | `while True` + `try` / `except` |
| the receipt | clean up: *Ready at* (`timedelta`) | `# REMOVED 47` |

**The new `main()`:**

```python
def main():                                    # CHANGED 47: the café stays open for many customers
    """Open the café: new customers, a report, then close."""
    check_menu()                               # a wrong price stops us here
    show_sign()
    print("Saved orders:", count_orders())
    while True:
        choice = input("\n[n]ew customer  [r]eport  [q]uit: ").strip().lower()
        try:
            if choice == "n":
                serve_customer()
            elif choice == "r":
                print("Sold so far:", export_report(), "-> report.csv")
            elif choice == "q":
                print("Capsule Café is closed. See you tomorrow!")
                break
            else:
                print("  Type n, r or q")
        except KeyboardInterrupt:              # Ctrl+C -> cancel this customer
            print("\n  OK, cancelled.")
        except Exception as e:                 # the last safety net
            print("Sorry, something went wrong:", e)
```

**v0.6 is 5 small files** — no file is long, and each one has one job:

| file | lines |
|---|---|
| [`tools.py`](code/tools.py) | 32 |
| [`cafe_menu.py`](code/cafe_menu.py) | 50 |
| [`order.py`](code/order.py) | 49 |
| [`storage.py`](code/storage.py) | 41 |
| [`cafe.py`](code/cafe.py) | 143 |

**Phase 6 in the café:**

| episode | idea | in the café |
|---|---|---|
| 41 | modules, `import`, `__main__` | 5 files — **stay** |
| 42 | `datetime` | the time on the receipt — **stays** · *Ready at* — practice |
| 43 | files, `FileNotFoundError` | saved orders — **stay** |
| 44 | JSON + CSV | `orders.json`, `report.csv` — **stay** |
| 45–46 | venv, `requirements.txt`, Git, `.gitignore` | ready for GitHub — **stay** |
| 47 | a loop over customers | the café stays open |

**Run it:** 2 customers, a wrong key, the report, then close:

<!-- run:start -->
```
==============================
   Welcome to Capsule Café
==============================
Open daily: 8 AM - 12 AM

Saved orders: 0

[n]ew customer  [r]eport  [q]uit: n
MENU
1)      Tea     20      EGP
2)      Latte   60      EGP
3)      Cake    85      EGP
4)      Cookie  30      EGP
5)      Special 75      EGP
Cheapest: Tea (20 EGP)
Today's special: Hot Chocolate 75 EGP
Spend 200 EGP or more: 10% off!
Capsule card: 5% off

Your name (Enter to skip): sara
Hi Sara - what would you like?
Do you have a Capsule card? (yes/no): yes
Add: tea, latte, cake, cookie, special - or: 2 latte, cart, undo, done
Add: 2 tea
  + tea, tea
Add: latte
  + latte
Add: done
Total: 100 EGP
To pay: 95.00 EGP
You pay: 200

------------------------------
Order for Sara
Time: 28/11/2026 14:35
Your order: Latte, Tea, Tea
Latte x1 = 60 EGP
Tea x2 = 40 EGP
------------------------------
Total: 100 EGP
Discount: 5.00 EGP
To pay: 95.00 EGP
Paid: 200.00 EGP
Change: 105.00 EGP
------------------------------
You got 2 stars
Spend 50 EGP more for 1 more star
+ a FREE cookie for you!
==============================
Thank you, Sara! See you soon :)

[n]ew customer  [r]eport  [q]uit: n
MENU
1)      Tea     20      EGP
2)      Latte   60      EGP
3)      Cake    85      EGP
4)      Cookie  30      EGP
5)      Special 75      EGP
Cheapest: Tea (20 EGP)
Today's special: Hot Chocolate 75 EGP
Spend 200 EGP or more: 10% off!
Capsule card: 5% off

Your name (Enter to skip):
Hi Guest - what would you like?
Do you have a Capsule card? (yes/no): no
Add: tea, latte, cake, cookie, special - or: 2 latte, cart, undo, done
Add: cake
  + cake
Add: special
  + special
Add: done
Total: 160 EGP
To pay: 160.00 EGP
You pay: 200

------------------------------
Order for Guest
Time: 28/11/2026 14:35
Your order: Cake, Special
Cake x1 = 85 EGP
Hot Chocolate x1 = 75 EGP
------------------------------
Total: 160 EGP
Discount: 0.00 EGP
To pay: 160.00 EGP
Paid: 200.00 EGP
Change: 40.00 EGP
------------------------------
You got 3 stars
Spend 40 EGP more for 1 more star
==============================
Thank you, Guest! See you soon :)

[n]ew customer  [r]eport  [q]uit: x
  Type n, r or q

[n]ew customer  [r]eport  [q]uit: r
Sold so far: {'tea': 2, 'latte': 1, 'cake': 1, 'special': 1} -> report.csv

[n]ew customer  [r]eport  [q]uit: q
Capsule Café is closed. See you tomorrow!
```
<!-- run:end -->

> **Next phase:** OOP — `MenuItem`, `Order` and `Customer` become classes.

## Files

| file | what is it |
|---|---|
| [`slides.pdf`](slides.pdf) | the episode slides |
| [`code/cafe.py`](code/cafe.py) | **Capsule Café v0.6** — `cafe.py` + `tools.py`, `cafe_menu.py`, `order.py`, `storage.py` |
| [`code/`](code) | every example from the episode — run and change them |
| [`assignment.pdf`](assignment.pdf) | **the phase assignment** — 15 questions, 5 outputs, 10 projects |
| [`assignment_solutions.py`](assignment_solutions.py) | solutions for the 10 projects |

---

[← Episode 46](../../phase-6-modules-files-and-tools/episode-46-git-and-github) · [Phase 6](../README.md) · [Course home](../../README.md)
