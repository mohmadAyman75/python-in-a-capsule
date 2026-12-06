# Episode 40 · Debugging in VS Code + Café v0.5

**Use the VS Code debugger — and make the café crash-proof**

> **Capsule Café v0.5** is finished in this episode: the same café — now it never crashes.

## What you will learn

- What is a debugger?
- The debugger in VS Code
- How to use it
- Let’s find a bug
- Capsule Café v0.5: Never crash
- Part 1: 1–20 only, and a helpful menu
- Part 2: The safety net
- Run it: Try to break it

## Capsule Café — this episode

> **Joining here?** You don't need the old episodes: take the [`cafe.py` of episode 39](../episode-39-try-except-else-finally-raise/code/cafe.py) (226 lines) — start reading at `main()`.

Look for `# NEW 40` and `# CHANGED 40` (and `# REMOVED 40`) in [`cafe_v0_5.py`](code/cafe_v0_5.py).

**v0.5**: try to break it — you can't. And the `DEBUG` prints go: the debugger shows the values without changing the code.

| part | what we add | how |
|---|---|---|
| `take_order()` | `99 latte`? → from 1 to 20 only | a chained comparison |
| `take_order()` | `pizza` → shows what we have | `", ".join(menu)` |
| `main()` | the last safety net | `except Exception as e` |
| Settings | clean up: `DEBUG` | `# REMOVED 40` |

**The new lines:**

```python
# Settings
# REMOVED 40: DEBUG - the VS Code debugger shows the values without extra prints

# The café, part by part
def take_order():
    """Ask for items until done. Return the order list."""
    order = []
    print("Add:", ", ".join(menu), "- or: 2 latte, cart, undo, done")
    while True:
        item = input("Add: ").strip().lower()
        if item == "done":
            break
        if item in commands:                   # undo or cart
            commands[item](order)
            continue
        how_many = 1                           # "2 latte" -> 2 lattes
        parts = item.split()
        if len(parts) == 2 and parts[0].isdigit():
            how_many, item = int(parts[0]), parts[1]
        if not 1 <= how_many <= 20:            # NEW 40: 99 lattes? no
            print("  From 1 to 20, please")
            continue
        if item not in menu:
            print("  Not on the menu! We have:", ", ".join(menu))   # CHANGED 40
            continue
        add_items(order, *([item] * how_many))
    return order

def make_bill(cart, has_card):                 # CHANGED 40: no DEBUG print any more
    """Do the math. Return a dict with every number of the bill."""
    total = cart_total(cart)
    discount = discount_for(total, has_card)
    print(f"Total: {total} EGP")
    print(f"To pay: {total - discount:.2f} EGP")
    return {
        "total": total,
        "discount": discount,
        "to_pay": total - discount,
        "stars": total // star_price,                     # how many 50s fit?
        "next_star": star_price - total % star_price,     # how much more for the next star
        "free_cookie": total >= 200 or has_card,
    }

# main: the whole café in 10 lines
def main():                                    # read main() and you know the whole café
    """Serve 1 customer, from hello to the receipt."""
    check_menu()                               # a wrong price stops us here
    try:
        show_sign()
        show_menu()
        name, has_card = say_hello()
        order = take_order()
        cart = make_cart(order)
        bill = make_bill(cart, has_card)
        paid, change = pay(bill["to_pay"])
        print_receipt(name, order, cart, bill, paid, change)
    except KeyboardInterrupt:                  # Ctrl+C -> a friendly goodbye
        print("\nOK, see you next time!")
    except Exception as e:                     # NEW 40: the last safety net
        print("Sorry, something went wrong:", e)
```

**Phase 5 in the café:**

| episode | idea | in the café |
|---|---|---|
| 38 | tracebacks, print debugging | the `DEBUG` prints — practice |
| 39 | `try` / `except` / `else`, `raise` | `ask_money()`, `check_menu()`, Ctrl+C — **stay** |
| 40 | the debugger, `except Exception` | 1–20, the menu message, the safety net — **stay** |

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
Add: pizza
  Not on the menu! We have: tea, latte, cake, cookie, special
Add: 99 latte
  From 1 to 20, please
Add: 2 tea
  + tea, tea
Add: latte
  + latte
Add: done
Total: 100 EGP
To pay: 95.00 EGP
You pay: abc
  Please type a number, like 150 or 99.5
You pay: 150

------------------------------
Order for Sara
Your order: Latte, Tea, Tea
Latte x1 = 60 EGP
Tea x2 = 40 EGP
------------------------------
Total: 100 EGP
Discount: 5.00 EGP
To pay: 95.00 EGP
Paid: 150.00 EGP
Change: 55.00 EGP
------------------------------
You got 2 stars
Spend 50 EGP more for 1 more star
+ a FREE cookie for you!
==============================
Thank you, Sara! See you soon :)
```
<!-- run:end -->

> **Next episode (41):** modules — the café splits into small files.

## Files

| file | what is it |
|---|---|
| [`slides.pdf`](slides.pdf) | the episode slides |
| [`code/cafe_v0_5.py`](code/cafe_v0_5.py) | **Capsule Café v0.5** — the end of phase 5 (it is your `cafe.py`) |
| [`code/`](code) | every example from the episode — run and change them |
| [`assignment.pdf`](assignment.pdf) | **the phase assignment** — 15 questions, 5 outputs, 10 projects |
| [`assignment_solutions.py`](assignment_solutions.py) | solutions for the 10 projects |

---

[← Episode 39](../../phase-5-errors-and-debugging/episode-39-try-except-else-finally-raise) · [Phase 5](../README.md) · [Course home](../../README.md)
