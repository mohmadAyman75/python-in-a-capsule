# ==================================================
#  Capsule Café v0.2  -  cafe.py
#  ONE file that grows. Every episode adds a few lines.
#
#  This is the file at the end of episode 20 (end of phase 2).
#  It starts from the file of episode 19.
#  Look for  # NEW 20  and  # CHANGED 20  to see what we added:
#    - import random: a new special every time
#    - the lucky game: guess 1-5 in 2 tries -> 5% more off
# ==================================================

import random                            # NEW 20: a ready-made tool for random things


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
special = random.choice("Spanish Latte,Hot Chocolate,Mango Juice".split(","))   # CHANGED 20: a new special every time!
special_price = 75
is_open = True      # bool
discount_percent = 10    # 10% off when you spend 200 EGP or more
card_percent = 5         # or 5% off with a Capsule card
star_price = 50          # every 50 EGP = 1 star
coupon_code = "CAPSULE5"     # a secret code for 5% more off

print("MENU")
print("Tea", tea_price, "EGP", sep="\t")
print("Latte", latte_price, "EGP", sep="\t")
print("Cake", cake_price, "EGP", sep="\t")
print(f"Today's special: {special} {special_price} EGP")
print("Open now:", is_open)
print(f"Spend 200 EGP or more: {discount_percent}% off!")
print(f"Capsule card: {card_percent}% off")
print()


# ---------- 3. Hello  (input: episode 08) ----------
# input() always gives TEXT. A name is text -> no casting.
name = input("Your name (Enter to skip): ").strip().title()   # you can skip it
if not name:                                       # empty text "" is falsy
    name = "Guest"
print("Hi", name, "- what would you like?")
has_card = input("Do you have a Capsule card? (yes/no): ").strip().lower() == "yes"

phone = input("Phone number: ").replace(" ", "")   # "010 1234 5678" works too
phone_ok = len(phone) == 11                        # Egyptian numbers have 11 digits
while not phone_ok:                                # ask again until it is right
    print("A phone number has 11 digits. Try again.")
    phone = input("Phone number: ").replace(" ", "")
    phone_ok = len(phone) == 11
print("Phone OK:", phone_ok)
order_number = phone[-3:]                          # the last 3 digits
hidden_phone = phone[:3] + "*" * 5 + phone[-3:]    # hide the middle
cup_letter = name[0]                               # the first letter


# ---------- 4. The order  (episode 08) ----------
# Add items one by one, like the buttons of a real cashier.
tea_count = 0
latte_count = 0
cake_count = 0
special_count = 0
print("Add items: tea, latte, cake or special. Type done to finish.")
while True:                                        # forever ... until break
    item = input("Add: ").strip().lower()
    if item == "done":
        break                                      # leave the loop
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
            continue                               # skip the line below, ask again
    print(f"  + 1 {item}")

size = "M"                                         # medium is the normal size
if latte_count:                                    # 0 is falsy -> no latte, no question
    size = input("Latte size? (S/M/L): ").strip().upper()
    match size:
        case "S" | "SMALL":
            size = "S"
            latte_price = latte_price - 10
        case "L" | "LARGE":
            size = "L"
            if has_card:                           # an if inside an if (nested)
                print("Capsule card: LARGE for the price of M!")
            else:
                latte_price = latte_price + 15
        case _:                                    # anything else -> medium
            size = "M"


# ---------- 5. The bill  (episode 08) ----------
tea_total = tea_count * tea_price
latte_total = latte_count * latte_price
cake_total = cake_count * cake_price
special_total = special_count * special_price
total = tea_total + latte_total + cake_total + special_total

coupon_percent = 0                                 # no coupon yet
for attempt in range(3):                           # 3 tries
    code = input("Coupon code (Enter = no coupon): ").strip().upper()
    if not code:
        break                                      # no coupon -> stop asking
    if code == coupon_code:
        coupon_percent = 5
        print("Coupon OK: 5% more off!")
        break                                      # found it -> stop asking
    print("Wrong code")
else:                                              # runs only if we never hit break
    print("No more tries")

game_percent = 0                                   # NEW 20: the lucky game
play = input("Play the lucky game? (yes/no): ").strip().lower()   # NEW 20
if play == "yes":                                  # NEW 20
    secret = random.randint(1, 5)                  # a random number from 1 to 5
    for attempt in range(2):                       # 2 tries
        guess = input("  Guess a number from 1 to 5: ").strip()
        if guess == str(secret):
            game_percent = 5
            print("  You win: 5% more off!")
            break
        print("  No!")
    else:
        print(f"  It was {secret}. Next time!")

if total >= 200:                                   # the discount has rules
    discount = total * discount_percent / 100
elif has_card:
    discount = total * card_percent / 100
else:
    discount = 0
discount = discount + total * (coupon_percent + game_percent) / 100    # CHANGED 20: + the game
to_pay = total - discount
stars = total // star_price                    # how many 50s fit?  ( // )
next_star = star_price - total % star_price    # what is left?      ( % )

if stars >= 10:                                    # check the biggest first
    level = "Gold"
elif stars >= 5:
    level = "Silver"
else:
    level = "Bronze"

free_cookie = total >= 200 or has_card         # one of them is enough
vip = has_card and stars >= 5                  # we need both

print(f"Total: {total} EGP")
print(f"To pay: {to_pay:.2f} EGP")


# ---------- 6. Pay  (float: episode 08) ----------
people = int(input("How many people will pay? "))   # split the bill
each = to_pay / people
print(f"Each person pays {each:.2f} EGP")

# Money can have decimals (like 100.5) -> float().
# Two steps this time, so you can see the text first:
paid_text = input("You pay: ")   # text:   "200"
paid = float(paid_text)          # number: 200.0
while paid < to_pay:                               # keep asking until it is enough
    print(f"You need {to_pay - paid:.2f} EGP more!")
    paid = paid + float(input("Add: "))            # this line moves us out of the loop
change = paid - to_pay
enough_money = paid >= to_pay


# ---------- 7. The receipt  (str: episode 08) ----------
print()
print("-" * 30)
print(f"Order #{order_number}  -  {name}")
print(f"Phone: {hidden_phone}")
print(f"On your cup: {cup_letter}")
if tea_count > 0:                                  # no more "x0" lines
    print(f"Tea x{tea_count} = {tea_total} EGP")
if latte_count > 0:
    print(f"Latte ({size}) x{latte_count} = {latte_total} EGP")    # + the size
if cake_count > 0:
    print(f"Cake x{cake_count} = {cake_total} EGP")
if special_count > 0:
    print(f"{special} x{special_count} = {special_total} EGP")
print("-" * 30)
print(f"Total: {total} EGP")
print(f"Discount: {discount:.2f} EGP")
print(f"To pay: {to_pay:.2f} EGP")
print(f"Split: {people} people, {each:.2f} EGP each")
print(f"Paid: {paid:.2f} EGP")
print(f"Enough money: {enough_money}")
print(f"Change: {change:.2f} EGP")
left = int(change)                                 # the change in notes, biggest first
for note_text in "200 100 50 20 10 5 1".split():   # outer loop = every note
    note = int(note_text)
    while left >= note:                            # inner loop = how many of this note
        print(f"  {note} EGP")
        left -= note
print("-" * 30)
star_word = "star" if stars == 1 else "stars"    # a one-line if
print(f"You got {stars} {star_word}")
print("Stars card:")                               # 2 rows x 5 boxes
for row in range(2):                               # outer loop = the rows
    for col in range(1, 6):                        # inner loop = the boxes in one row
        box = row * 5 + col                        # row 0: boxes 1-5, row 1: boxes 6-10
        if box <= stars:
            print("[x]", end=" ")
        else:
            print("[ ]", end=" ")
    print()                                        # new row
print(f"Spend {next_star} EGP more for 1 more star")
print(f"Level: {level}")
if free_cookie:                                    # True -> we do something
    print("+ a FREE cookie for you!")
if vip:
    print("You are a VIP :)")
print("-" * 30)
print(f"Thank you, {name}! See you soon :)")

items = tea_count + latte_count + cake_count + special_count
for number in range(1, items + 1):                 # 1 ... items
    print(f"Making item {number} of {items}...")

for seconds in range(3, 0, -1):                    # 3, 2, 1
    print("Your order is ready in", seconds)
print("Your order is ready. Enjoy :)")
