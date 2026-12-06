# Episode 46 · Git and GitHub

**Save every version of your code — and share it with the world**

## What you will learn

- Why Git?
- Setup (once)
- The 3 steps
- Your first commit
- .gitignore: Don’t save these
- Put it on GitHub
- Your daily loop
- A good README

## Capsule Café — this episode

> **Joining here?** You don't need the old episodes: take the café files from [episode 45](../episode-45-pip-and-virtual-environments/code) (`tools.py` 32 · `cafe_menu.py` 50 · `order.py` 49 · `storage.py` 41 · `cafe.py` 130 lines) and run `python cafe.py`.

Look for `# NEW 46` and `# CHANGED 46` in [`tools.py`](code/tools.py), [`cafe_menu.py`](code/cafe_menu.py), [`order.py`](code/order.py), [`storage.py`](code/storage.py), [`cafe.py`](code/cafe.py).

**No new Python lines** — the café gets ready for GitHub: a `.gitignore` and a `README.md`.

| part | what we add | how |
|---|---|---|
| `.gitignore` (new) | what Git must NOT save: `.venv`, `orders.json` … | customer data stays private |
| `README.md` (new) | what the café is, how to run it, the files | Markdown |

**`.gitignore`:**

```
# Files Git should NOT save
.venv/
__pycache__/
# real customer data stays private
orders.txt
orders.json
report.csv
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

> **Next episode (47):** the phase project — **Capsule Café v0.6**.

## Files

| file | what is it |
|---|---|
| [`slides.pdf`](slides.pdf) | the episode slides |
| [`code/cafe.py`](code/cafe.py) | **Capsule Café** — `cafe.py` + its modules: `tools.py`, `cafe_menu.py`, `order.py`, `storage.py` |

---

[← Episode 45](../../phase-6-modules-files-and-tools/episode-45-pip-and-virtual-environments) · [Phase 6](../README.md) · [Course home](../../README.md)
