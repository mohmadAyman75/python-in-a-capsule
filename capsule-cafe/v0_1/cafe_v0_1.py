# ==================================================
#  Capsule Café v0.1  -  cafe.py
#  ONE file that grows. Every episode adds a few lines.
#
#  This is the file at the end of episode 13 (end of phase 1).
#  It starts from the file of episode 12.
#  Look for  # NEW 13  to see what we added:
#    - today's special: a new item in EVERY part of the file
#    - split the bill between friends
# ==================================================


# ---------- 1. The sign  (print: episodes 04 + 05) ----------
welcome = "Welcome to Capsule Café"
print("=" * 30)
print(f"{welcome:^30}")                  # ^30 puts it in the middle
print("=" * 30)
print("Open daily: 8 AM - 12 AM")
print()


# ---------- 2. The menu  (variables + types: episodes 06 + 07) ----------
tea_price = 20      # int
latte_price = 60    # int
cake_price = 85     # int
special = "Spanish Latte"    # NEW 13: change it every day!
special_price = 75           # NEW 13
is_open = True      # bool
discount_percent = 10    # opening week, 10% off everything
star_price = 50          # every 50 EGP = 1 star

print("MENU")
print("Tea", tea_price, "EGP", sep="\t")
print("Latte", latte_price, "EGP", sep="\t")
print("Cake", cake_price, "EGP", sep="\t")
print(f"Today's special: {special} {special_price} EGP")   # NEW 13
print("Open now:", is_open)
print(f"Opening week: {discount_percent}% off everything!")
print()


# ---------- 3. Hello  (input: episode 08) ----------
# input() always gives TEXT. A name is text -> no casting.
name = input("Your name: ").strip().title()          # "  sara " -> "Sara"
print("Hi", name, "- what would you like?")
has_card = input("Do you have a Capsule card? (yes/no): ").strip().lower() == "yes"

phone = input("Phone number: ").replace(" ", "")   # "010 1234 5678" works too
phone_ok = len(phone) == 11                        # Egyptian numbers have 11 digits
print("Phone OK:", phone_ok)
order_number = phone[-3:]                          # the last 3 digits
hidden_phone = phone[:3] + "*" * 5 + phone[-3:]    # hide the middle
cup_letter = name[0]                               # the first letter


# ---------- 4. The order  (int: episode 08) ----------
# "How many" is a whole number -> int(), right away.
# Without int():  "2" * 20  ->  "22222222222222222222"
tea_count = int(input("How many tea? "))
latte_count = int(input("How many latte? "))
cake_count = int(input("How many cake? "))
special_count = int(input(f"How many {special}? "))    # NEW 13


# ---------- 5. The bill  (episode 08) ----------
tea_total = tea_count * tea_price
latte_total = latte_count * latte_price
cake_total = cake_count * cake_price
special_total = special_count * special_price                     # NEW 13
total = tea_total + latte_total + cake_total + special_total      # CHANGED 13: + special_total

discount = total * discount_percent / 100      # 10% of the total
to_pay = total - discount
stars = total // star_price                    # how many 50s fit?  ( // )
next_star = star_price - total % star_price    # what is left?      ( % )

free_cookie = total >= 200 or has_card         # one of them is enough
vip = has_card and stars >= 5                  # we need both

print(f"Total: {total} EGP")
print(f"To pay: {to_pay:.2f} EGP")


# ---------- 6. Pay  (float: episode 08) ----------
people = int(input("How many people will pay? "))   # NEW 13: split the bill
each = to_pay / people                              # NEW 13
print(f"Each person pays {each:.2f} EGP")           # NEW 13

# Money can have decimals (like 100.5) -> float().
# Two steps this time, so you can see the text first:
paid_text = input("You pay: ")   # text:   "200"
paid = float(paid_text)          # number: 200.0
change = paid - to_pay
enough_money = paid >= to_pay


# ---------- 7. The receipt  (str: episode 08) ----------
print()
print("-" * 30)
print(f"Order #{order_number}  -  {name}")
print(f"Phone: {hidden_phone}")
print(f"On your cup: {cup_letter}")
print(f"Tea x{tea_count} = {tea_total} EGP")
print(f"Latte x{latte_count} = {latte_total} EGP")
print(f"Cake x{cake_count} = {cake_total} EGP")
print(f"{special} x{special_count} = {special_total} EGP")    # NEW 13
print("-" * 30)
print(f"Total: {total} EGP")
print(f"Discount: {discount:.2f} EGP")
print(f"To pay: {to_pay:.2f} EGP")
print(f"Split: {people} people, {each:.2f} EGP each")         # NEW 13
print(f"Paid: {paid:.2f} EGP")
print(f"Enough money: {enough_money}")
print(f"Change: {change:.2f} EGP")
print("-" * 30)
print(f"Stars: {stars}")
print(f"Spend {next_star} EGP more for 1 more star")
print(f"Free cookie: {free_cookie}")
print(f"VIP: {vip}")
print("-" * 30)
print(f"Thank you, {name}! See you soon :)")
