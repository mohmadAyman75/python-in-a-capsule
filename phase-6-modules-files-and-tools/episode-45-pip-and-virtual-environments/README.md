# Episode 45 · pip and Virtual Environments

**Install packages from the internet — the clean way**

## What you will learn

- Packages: Code from the world
- Pip commands
- The problem
- A virtual environment
- VS Code knows about it
- Try a package: rich
- requirements.txt

## Capsule Café — this episode

> **Joining here?** You don't need the old episodes: take the café files from [episode 44](../episode-44-json-and-csv/code) (`tools.py` 32 · `cafe_menu.py` 50 · `order.py` 49 · `storage.py` 41 · `cafe.py` 128 lines) and run `python cafe.py`.

Look for `# NEW 45` and `# CHANGED 45` in [`tools.py`](code/tools.py), [`cafe_menu.py`](code/cafe_menu.py), [`order.py`](code/order.py), [`storage.py`](code/storage.py), [`cafe.py`](code/cafe.py).

**No new Python lines this time** — this episode is about tools. The café needs no extra packages, and `requirements.txt` says so.

| part | what we add | how |
|---|---|---|
| `requirements.txt` (new) | the list of packages the café needs: none yet | `pip install -r requirements.txt` |
| your folder | a `.venv` for the course | `python -m venv .venv` |

**`requirements.txt`:**

```
# Capsule Café needs no extra packages - only the standard library.
# One package per line, like:  rich==13.9.4
# Install everything here with:  pip install -r requirements.txt
```

**Run it:**

<!-- run:start -->
```
==============================
   Welcome to Capsule Café
==============================
Open daily: 8 AM - 12 AM

Orders so far: 0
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
Add: cake
  + cake
Add: undo
  - 1 cake
Add: cart
  2 x tea
  1 x latte
Add: special
  + special
Add: done
Total: 175 EGP
To pay: 166.25 EGP
You pay: 300

------------------------------
Order for Sara
Time: 28/11/2026 14:35
Ready at: 14:45
Your order: Latte, Special, Tea, Tea
Hot Chocolate x1 = 75 EGP
Latte x1 = 60 EGP
Tea x2 = 40 EGP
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
==============================
Thank you, Sara! See you soon :)
Sold so far: {'tea': 2, 'latte': 1, 'special': 1} -> report.csv
```
<!-- run:end -->

> **Next episode (46):** Git and GitHub — put the café online.

## Files

| file | what is it |
|---|---|
| [`slides.pdf`](slides.pdf) | the episode slides |
| [`code/cafe.py`](code/cafe.py) | **Capsule Café** — `cafe.py` + its modules: `tools.py`, `cafe_menu.py`, `order.py`, `storage.py` |
| [`code/`](code) | every example from the episode — run and change them |

---

[← Episode 44](../../phase-6-modules-files-and-tools/episode-44-json-and-csv) · [Phase 6](../README.md) · [Course home](../../README.md)
