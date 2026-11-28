# ==================================================
#  Capsule Café v0.2  -  cafe.py
#  ONE file that grows. Every episode adds a few lines.
#
#  This is the file at the end of episode 20 (end of phase 2).
#  It starts from the file of episode 19.
#  Look for  # NEW 20  and  # CHANGED 20  and  # REMOVED 20  to see what we added:
#    - import random: a new special every time, and 1 lucky customer in 10
#    - clean up: latte size, coupon, VIP, stars card and countdown were practice - the café keeps its core
# ==================================================

import random                                  # NEW 20: ready-made tools for random things


# ---------- 1. The sign ----------
welcome = "Welcome to Capsule Café"
print("=" * 30)
print(f"{welcome:^30}")                  # ^30 puts it in the middle
print("=" * 30)
print("Open daily: 8 AM - 12 AM")
print()


# ---------- 2. The menu ----------
tea_price = 20
latte_price = 60
cake_price = 85
special = random.choice("Spanish Latte,Hot Chocolate,Mango Juice".split(","))   # CHANGED 20: a new special every time
special_price = 75
# REMOVED 20: is_open - the sign already says when we are open
discount_percent = 10        # 10% off when you spend 200 EGP or more
card_percent = 5             # or 5% off with a Capsule card
star_price = 50              # every 50 EGP = 1 star

print("MENU")
print("Tea", tea_price, "EGP", sep="\t")
print("Latte", latte_price, "EGP", sep="\t")
print("Cake", cake_price, "EGP", sep="\t")
print(f"Today's special: {special} {special_price} EGP")
print(f"Spend 200 EGP or more: {discount_percent}% off!")
print(f"Capsule card: {card_percent}% off")
print()


# ---------- 3. Hello ----------
name = input("Your name (Enter to skip): ").strip().title()
if not name:                                   # empty text "" is falsy
    name = "Guest"
print("Hi", name, "- what would you like?")
has_card = input("Do you have a Capsule card? (yes/no): ").strip().lower() == "yes"


# ---------- 4. The order ----------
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

# REMOVED 20: the latte size (size, latte_price) - our practice for match in episode 15


# ---------- 5. The bill ----------
tea_total = tea_count * tea_price
latte_total = latte_count * latte_price
cake_total = cake_count * cake_price
special_total = special_count * special_price
total = tea_total + latte_total + cake_total + special_total

# REMOVED 20: the coupon (coupon_percent, code, attempt) and its discount line - our practice for for/else in episode 18
if total >= 200:                               # the discount has rules now
    discount = total * discount_percent / 100
elif has_card:
    discount = total * card_percent / 100
else:
    discount = 0
to_pay = total - discount
stars = total // star_price                    # how many 50s fit?
next_star = star_price - total % star_price    # how much more for the next star

free_cookie = total >= 200 or has_card
# REMOVED 20: vip - the free cookie is enough

print(f"Total: {total} EGP")
print(f"To pay: {to_pay:.2f} EGP")


# ---------- 6. Pay ----------
paid = float(input("You pay: "))
while paid < to_pay:                           # if -> while = keep asking
    print(f"You need {to_pay - paid:.2f} EGP more!")
    paid = paid + float(input("Add: "))        # this line moves us out of the loop
change = paid - to_pay


# ---------- 7. The receipt ----------
print()
print("-" * 30)
print(f"Order for {name}")
if tea_count > 0:                              # no more "x0" lines
    print(f"Tea x{tea_count} = {tea_total} EGP")
if latte_count > 0:
    print(f"Latte x{latte_count} = {latte_total} EGP")   # CHANGED 20
if cake_count > 0:
    print(f"Cake x{cake_count} = {cake_total} EGP")
if special_count > 0:
    print(f"{special} x{special_count} = {special_total} EGP")
print("-" * 30)
print(f"Total: {total} EGP")
print(f"Discount: {discount:.2f} EGP")
print(f"To pay: {to_pay:.2f} EGP")
print(f"Paid: {paid:.2f} EGP")
print(f"Change: {change:.2f} EGP")
print("-" * 30)
star_word = "star" if stars == 1 else "stars"   # a one-line if
print(f"You got {stars} {star_word}")
# REMOVED 20: the stars card (row, col, box) - our practice for loops in episodes 17 + 19
print(f"Spend {next_star} EGP more for 1 more star")
if free_cookie:                                # True -> do something
    print("+ a FREE cookie for you!")
if random.randint(1, 10) == 1:                 # NEW 20: 1 customer in 10 is lucky
    print("Lucky you: a FREE cake today!")
print("-" * 30)
print(f"Thank you, {name}! See you soon :)")
# REMOVED 20: the countdown (seconds) - our practice for while/for in episodes 16 + 17
