# ==================================================
#  Capsule Café  -  cafe.py
#  ONE file that grows. Every episode adds a few lines.
#
#  This is the file at the end of episode 14.
#  It starts from the file of episode 13 (Capsule Café v0.1).
#  Look for  # NEW 14  and  # CHANGED 14  to see what we added.
# ==================================================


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
special = "Spanish Latte"    # today's special - change it every day!
special_price = 75
is_open = True
discount_percent = 10        # CHANGED 14: 10% off when you spend 200 EGP or more
card_percent = 5             # NEW 14: or 5% off with a Capsule card
star_price = 50              # every 50 EGP = 1 star

print("MENU")
print("Tea", tea_price, "EGP", sep="\t")
print("Latte", latte_price, "EGP", sep="\t")
print("Cake", cake_price, "EGP", sep="\t")
print(f"Today's special: {special} {special_price} EGP")
print("Open now:", is_open)
print(f"Spend 200 EGP or more: {discount_percent}% off!")   # CHANGED 14
print(f"Capsule card: {card_percent}% off")                 # NEW 14
print()


# ---------- 3. Hello ----------
name = input("Your name: ").strip().title()
print("Hi", name, "- what would you like?")
has_card = input("Do you have a Capsule card? (yes/no): ").strip().lower() == "yes"


# ---------- 4. The order ----------
tea_count = int(input("How many tea? "))
latte_count = int(input("How many latte? "))
cake_count = int(input("How many cake? "))
special_count = int(input(f"How many {special}? "))


# ---------- 5. The bill ----------
tea_total = tea_count * tea_price
latte_total = latte_count * latte_price
cake_total = cake_count * cake_price
special_total = special_count * special_price
total = tea_total + latte_total + cake_total + special_total

if total >= 200:                               # CHANGED 14: the discount has rules now
    discount = total * discount_percent / 100
elif has_card:
    discount = total * card_percent / 100
else:
    discount = 0
to_pay = total - discount
stars = total // star_price                    # how many 50s fit?
next_star = star_price - total % star_price    # how much more for the next star

free_cookie = total >= 200 or has_card
vip = has_card and stars >= 5

print(f"Total: {total} EGP")
print(f"To pay: {to_pay:.2f} EGP")


# ---------- 6. Pay ----------
paid = float(input("You pay: "))
if paid < to_pay:                              # NEW 14
    print(f"You need {to_pay - paid:.2f} EGP more!")
change = paid - to_pay


# ---------- 7. The receipt ----------
print()
print("-" * 30)
print(f"Order for {name}")
if tea_count > 0:                              # CHANGED 14: no more "x0" lines
    print(f"Tea x{tea_count} = {tea_total} EGP")
if latte_count > 0:                            # CHANGED 14
    print(f"Latte x{latte_count} = {latte_total} EGP")
if cake_count > 0:                             # CHANGED 14
    print(f"Cake x{cake_count} = {cake_total} EGP")
if special_count > 0:                          # CHANGED 14
    print(f"{special} x{special_count} = {special_total} EGP")
print("-" * 30)
print(f"Total: {total} EGP")
print(f"Discount: {discount:.2f} EGP")
print(f"To pay: {to_pay:.2f} EGP")
print(f"Paid: {paid:.2f} EGP")
print(f"Change: {change:.2f} EGP")
print("-" * 30)
print(f"Stars: {stars}")
print(f"Spend {next_star} EGP more for 1 more star")
if free_cookie:                                # CHANGED 14: True -> do something
    print("+ a FREE cookie for you!")
if vip:                                        # CHANGED 14
    print("You are a VIP :)")
print("-" * 30)
print(f"Thank you, {name}! See you soon :)")
