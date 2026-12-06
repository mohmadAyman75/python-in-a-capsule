# Episode 39 · try / except / else / finally / raise

**Catch errors and keep your program running**

## What you will learn

- try / except
- The full shape
- else and finally
- One except per error type
- Read the message: as e
- raise: Create your own error
- Pattern: Ask until valid

## Capsule Café — this episode

> **Joining here?** You don't need the old episodes: take the [`cafe.py` of episode 38](../episode-38-errors-and-tracebacks/code/cafe.py) (204 lines) — start reading at `main()`.

Look for `# NEW 39` and `# CHANGED 39` in [`cafe.py`](code/cafe.py).

Catch the error — and keep the café running.

| part | what we add | how |
|---|---|---|
| Tools | `ask_money()`: `abc` → asks again | `try` · `except ValueError` · `else` |
| `pay()` | uses `ask_money()` twice | — |
| the café | `check_menu()`: a wrong price stops us with a clear message | `raise ValueError(...)` |
| `main()` | Ctrl+C → a friendly goodbye, no traceback | `except KeyboardInterrupt` |

**The new lines:**

```python
# Tools
def ask_money(question):                       # NEW 39: no crash on "abc"
    """Ask until the answer is a number like 150 or 99.5. Return it as a float."""
    while True:
        try:                                   # try the risky line
            money = float(input(question))
        except ValueError:                     # it failed -> say why, ask again
            print("  Please type a number, like 150 or 99.5")
        else:                                  # it worked -> give it back
            return money

# The café, part by part
def check_menu():                              # NEW 39: raise our own error
    """Stop the café if a price in the menu is wrong."""
    for item, price in menu.items():
        if price <= 0:
            raise ValueError(f"the price of {item} must be more than 0, not {price}")

def pay(to_pay):
    """Take the money until it is enough. Return (paid, change)."""
    paid = ask_money("You pay: ")               # CHANGED 39
    while paid < to_pay:
        print(f"You need {to_pay - paid:.2f} EGP more!")
        paid = paid + ask_money("Add: ")         # CHANGED 39
    return paid, paid - to_pay

# main: the whole café in 10 lines
def main():                                    # read main() and you know the whole café
    """Serve 1 customer, from hello to the receipt."""
    check_menu()                               # NEW 39: a wrong price stops us here
    try:                                       # NEW 39
        show_sign()
        show_menu()
        name, has_card = say_hello()
        order = take_order()
        cart = make_cart(order)
        bill = make_bill(cart, has_card)
        paid, change = pay(bill["to_pay"])
        print_receipt(name, order, cart, bill, paid, change)
    except KeyboardInterrupt:                  # NEW 39: Ctrl+C -> a friendly goodbye
        print("\nOK, see you next time!")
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
Add: done
Total: 185 EGP
To pay: 175.75 EGP
You pay: abc
  Please type a number, like 150 or 99.5
You pay: 200

------------------------------
Order for Sara
Your order: Cake, Latte, Tea, Tea
Cake x1 = 85 EGP
Latte x1 = 60 EGP
Tea x2 = 40 EGP
------------------------------
Total: 185 EGP
Discount: 9.25 EGP
To pay: 175.75 EGP
Paid: 200.00 EGP
Change: 24.25 EGP
------------------------------
You got 3 stars
Spend 15 EGP more for 1 more star
+ a FREE cookie for you!
==============================
Thank you, Sara! See you soon :)
```
<!-- run:end -->

**Try it:** set the cookie price to `-30` — `check_menu()` stops the café and says exactly what is wrong.

> **Next episode (40):** the VS Code debugger — and **v0.5**, a café that never crashes.

## Files

| file | what is it |
|---|---|
| [`slides.pdf`](slides.pdf) | the episode slides |
| [`code/cafe.py`](code/cafe.py) | **Capsule Café** — the file at the end of this episode |
| [`code/`](code) | every example from the episode — run and change them |

---

[← Episode 38](../../phase-5-errors-and-debugging/episode-38-errors-and-tracebacks) · [Phase 5](../README.md) · [Course home](../../README.md)
