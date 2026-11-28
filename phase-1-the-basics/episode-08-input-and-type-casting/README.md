# Episode 08 · Input and Type Casting

**Let the user type — and turn text into numbers**

> [!IMPORTANT]
> **Capsule Café has new code — starting from this episode.**
> From now on, Capsule Café is **one file, `cafe.py`, that grows**.
> Every episode opens the same file and adds a few lines. We never start from zero again.
>
> **من الحلقة دي كود Capsule Café اتغيّر:** بقى ملف واحد `cafe.py` بيكبر مع كل حلقة.
> كل حلقة بتفتح نفس الملف وتزوّد عليه سطور قليلة، ومش هنبدأ من الصفر تاني.

## What you will learn

- Input: The program asks
- Your first input()
- The big trap: It’s always text
- Type casting
- Cast it right away
- What can be converted?
- Examples: Age and currency
- Example: Split the bill

## Capsule Café — the new code

This file puts together **everything we learned so far** (episodes 04 → 08) in one program.
It has **7 parts**. In the next episodes we only add lines to these parts — the parts stay the same.

| part of the file | what it uses | from episode |
|---|---|---|
| 1. The sign | `print()` | 04 + 05 |
| 2. The menu | variables, `int`, `bool`, `sep=` | 05 + 06 + 07 |
| 3. Hello | `input()` — a name is text, no casting | **08** |
| 4. The order | `int(input())` — cast right away | **08** |
| 5. The bill | `*` and `+` with variables | 06 |
| 6. Pay | `float()` — in two steps | **08** |
| 7. The receipt | `str()` vs commas, `round()`, `end=` | 05 + **08** |

**[`code/cafe.py`](code/cafe.py)** — type it yourself, then run it:

<!-- code:start -->
```python
# ==================================================
#  Capsule Café  -  cafe.py
#
#  NEW CODE: from episode 08, Capsule Café is ONE file
#  that grows. Every episode adds a few lines to it.
#
#  This is the file at the end of episode 08.
#  Next episode: open THIS file and keep going.
# ==================================================


# ---------- 1. The sign  (print: episodes 04 + 05) ----------
print("==============================")
print("   Welcome to Capsule Café")
print("==============================")
print("Open daily: 8 AM - 12 AM")
print()


# ---------- 2. The menu  (variables + types: episodes 06 + 07) ----------
tea_price = 20      # int
latte_price = 60    # int
cake_price = 85     # int
is_open = True      # bool

print("MENU")
print("Tea", tea_price, "EGP", sep="\t")
print("Latte", latte_price, "EGP", sep="\t")
print("Cake", cake_price, "EGP", sep="\t")
print("Open now:", is_open)
print()


# ---------- 3. Hello  (input: episode 08) ----------
# input() always gives TEXT. A name is text -> no casting.
name = input("Your name: ")
print("Hi", name, "- what would you like?")


# ---------- 4. The order  (int: episode 08) ----------
# "How many" is a whole number -> int(), right away.
# Without int():  "2" * 20  ->  "22222222222222222222"
tea_count = int(input("How many tea? "))
latte_count = int(input("How many latte? "))
cake_count = int(input("How many cake? "))


# ---------- 5. The bill  (episode 08) ----------
tea_total = tea_count * tea_price
latte_total = latte_count * latte_price
cake_total = cake_count * cake_price
total = tea_total + latte_total + cake_total
print("Total:", total, "EGP")


# ---------- 6. Pay  (float: episode 08) ----------
# Money can have decimals (like 100.5) -> float().
# Two steps this time, so you can see the text first:
paid_text = input("You pay: ")   # text:   "200"
paid = float(paid_text)          # number: 200.0
change = paid - total


# ---------- 7. The receipt  (str: episode 08) ----------
print()
print("------------------------------")
print("Order for " + name)
print("Tea x" + str(tea_count))       # str(): number -> text, so + works
print("Latte x" + str(latte_count))
print("Cake x" + str(cake_count))
print("------------------------------")
print("Total:", total, "EGP")          # commas: no str() needed
print("Paid:", paid, "EGP")
print("Change:", round(change, 2), "EGP")   # round(): 100.1 - 85 gives 15.0999... !
print("------------------------------")
print("Thank you,", name, end="! ")
print("See you soon :)")
```
<!-- code:end -->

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
Open now: True

Your name: Sara
Hi Sara - what would you like?
How many tea? 2
How many latte? 1
How many cake? 1
Total: 185 EGP
You pay: 200

------------------------------
Order for Sara
Tea x2
Latte x1
Cake x1
------------------------------
Total: 185 EGP
Paid: 200.0 EGP
Change: 15.0 EGP
------------------------------
Thank you, Sara! See you soon :)
```
<!-- run:end -->

**Try it:** type `two` when it asks *How many tea?* — read the error. (We fix this in episode 39.)

> **Next episode (09):** open this same `cafe.py` and add the math — a discount and loyalty stars.

## Files

| file | what is it |
|---|---|
| [`slides.pdf`](slides.pdf) | the episode slides |
| [`code/cafe.py`](code/cafe.py) | **Capsule Café — the one file we grow** (start here) |
| [`code/`](code) | every example from the episode — run and change them |

---

[← Episode 07](../../phase-1-the-basics/episode-07-data-types) · [Phase 1](../README.md) · [Course home](../../README.md)
