# ==================================================
#  Capsule Café v0.1  -  cafe.py
#  ONE file that grows. Every episode adds a few lines.
#
#  This is the file at the end of episode 13 (end of phase 1).
#  It starts from the file of episode 12.
#  Look for  # NEW 13  and  # CHANGED 13  and  # REMOVED 13:
#    - today's special: a new item in EVERY part of the file
#    - clean up: we keep what the café needs and delete the rest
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
special = "Spanish Latte"    # NEW 13: today's special - change it every day!
special_price = 75           # NEW 13
is_open = True
discount_percent = 10        # opening week, 10% off everything
star_price = 50              # every 50 EGP = 1 star

print("MENU")
print("Tea", tea_price, "EGP", sep="\t")
print("Latte", latte_price, "EGP", sep="\t")
print("Cake", cake_price, "EGP", sep="\t")
print(f"Today's special: {special} {special_price} EGP")   # NEW 13
print("Open now:", is_open)
print(f"Opening week: {discount_percent}% off everything!")
print()


# ---------- 3. Hello ----------
name = input("Your name: ").strip().title()
print("Hi", name, "- what would you like?")
has_card = input("Do you have a Capsule card? (yes/no): ").strip().lower() == "yes"
# REMOVED 13: phone, phone_ok, order_number, hidden_phone, cup_letter - our practice for episode 11, the café does not need them


# ---------- 4. The order ----------
tea_count = int(input("How many tea? "))
latte_count = int(input("How many latte? "))
cake_count = int(input("How many cake? "))
special_count = int(input(f"How many {special}? "))    # NEW 13


# ---------- 5. The bill ----------
tea_total = tea_count * tea_price
latte_total = latte_count * latte_price
cake_total = cake_count * cake_price
special_total = special_count * special_price                    # NEW 13
total = tea_total + latte_total + cake_total + special_total     # CHANGED 13

discount = total * discount_percent / 100
to_pay = total - discount
stars = total // star_price                    # how many 50s fit?
next_star = star_price - total % star_price    # how much more for the next star

free_cookie = total >= 200 or has_card
vip = has_card and stars >= 5

print(f"Total: {total} EGP")
print(f"To pay: {to_pay:.2f} EGP")


# ---------- 6. Pay ----------
paid = float(input("You pay: "))               # CHANGED 13
change = paid - to_pay
# REMOVED 13: paid_text, enough_money - 1 line is enough, and the change already says it


# ---------- 7. The receipt ----------
print()
print("-" * 30)
print(f"Order for {name}")                     # CHANGED 13
print(f"Tea x{tea_count} = {tea_total} EGP")
print(f"Latte x{latte_count} = {latte_total} EGP")
print(f"Cake x{cake_count} = {cake_total} EGP")
print(f"{special} x{special_count} = {special_total} EGP")    # NEW 13
print("-" * 30)
print(f"Total: {total} EGP")
print(f"Discount: {discount:.2f} EGP")
print(f"To pay: {to_pay:.2f} EGP")
print(f"Paid: {paid:.2f} EGP")
print(f"Change: {change:.2f} EGP")
print("-" * 30)
print(f"Stars: {stars}")
print(f"Spend {next_star} EGP more for 1 more star")
print(f"Free cookie: {free_cookie}")
print(f"VIP: {vip}")
print("-" * 30)
print(f"Thank you, {name}! See you soon :)")
