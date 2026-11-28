# Episode 37 · Project: Capsule Café v0.4

**Phase 4 project — the same café, rebuilt with clean functions**

> **Capsule Café v0.4** is finished in this episode: every part is now a function, and `main()` runs them in order.


## What you will learn

- Why rebuild it?
- Every part becomes a function
- Functions that return a dict or a tuple
- main(): The conductor
- What we used in phase 4
- Assignment 4

## Capsule Café — this episode

> **Joining here?** You don't need the old episodes: take the [`cafe.py` of episode 36](../episode-36-recursion/code/cafe.py) (196 lines) — its parts: 0. Tools · 1. The sign · 2. The menu · 3. Hello · 4. The order · 5. The bill · 6. Pay · 7. The receipt.

Look for `# CHANGED 37`, `# NEW 37` and `# REMOVED 37` in [`code/cafe_v0_4.py`](code/cafe_v0_4.py).

Phase 4 gave us small tools (part 0). Now **every part** of the café becomes a function with a clear name — the code inside is the **same code** you already wrote, moved into a function. Clean-up: `combo`, `show_info` and the countdown were practice.

| function | its job | was part |
|---|---|---|
| `show_sign()` | the sign | 1. The sign |
| `show_menu()` | the menu + offers | 2. The menu |
| `say_hello()` | name + card → returns a **tuple** | 3. Hello |
| `take_order()` | the order loop → returns the **list** | 4. The order |
| `make_bill(cart, has_card)` | all the math → returns a **dict** | 5. The bill |
| `pay(to_pay)` | take the money → returns `(paid, change)` | 6. Pay |
| `print_receipt(...)` | the receipt | 7. The receipt |
| `main()` | calls all of them, in order | **new** |

**Read `main()` and you know the whole café** — you don't need to read the other lines to start:

```python
def main():                                    # NEW 37: read main() and you know the whole café
    """Serve 1 customer, from hello to the receipt."""
    show_sign()
    show_menu()
    name, has_card = say_hello()
    order = take_order()
    cart = make_cart(order)
    bill = make_bill(cart, has_card)
    paid, change = pay(bill["to_pay"])
    print_receipt(name, order, cart, bill, paid, change)


main()                                         # NEW 37: 1 call starts everything
```

**Phase 4 in the café** — what stays and what was practice:

| episode | idea | in the café |
|---|---|---|
| 31 | `def`, `return`, docstrings | `print_line`, `percent_of`, `ask_yes` — **stay** |
| 32 | default + keyword arguments | `print_line("=")`, `print_line(char="=")` — **stay** |
| 33 | `*args`, `**kwargs` | `add_items` — **stays** · `combo`, `show_info` — practice |
| 34 | scope: in with parameters, out with return | `make_cart`, `cart_total`, `discount_for` — **stay** |
| 35 | functions as values, `key=`, `lambda`, `map` | `commands`, cheapest, biggest first — **stay** |
| 36 | recursion | `countdown` — practice |
| 37 | refactoring + `main()` | every part is a function |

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
```
<!-- run:end -->

> **Next phase:** errors — the café must never crash (try typing a letter when it asks *You pay*).

## Files

| file | what is it |
|---|---|
| [`slides.pdf`](slides.pdf) | the episode slides |
| [`code/cafe_v0_4.py`](code/cafe_v0_4.py) | **Capsule Café v0.4** — the end of phase 4 (it is your `cafe.py`) |
| [`code/`](code) | every example from the episode — run and change them |
| [`assignment.pdf`](assignment.pdf) | **the phase assignment** — 15 questions, 5 outputs, 10 projects |
| [`assignment_solutions.py`](assignment_solutions.py) | solutions for the 10 projects |

---

[← Episode 36](../../phase-4-functions/episode-36-recursion) · [Phase 4](../README.md) · [Course home](../../README.md)
