# ==================================================
#  Capsule Café  -  cafe.py
#  ONE file that grows. Every episode adds a few lines.
#
#  This is the file at the end of episode 19.
#  It starts from the file of episode 18.
#  Look for  # NEW 19  and  # CHANGED 19  to see what we added.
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
discount_percent = 10        # 10% off when you spend 200 EGP or more
card_percent = 5             # or 5% off with a Capsule card
star_price = 50              # every 50 EGP = 1 star

print("MENU")
print("Tea", tea_price, "EGP", sep="\t")
print("Latte", latte_price, "EGP", sep="\t")
print("Cake", cake_price, "EGP", sep="\t")
print(f"Today's special: {special} {special_price} EGP")
print("Open now:", is_open)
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
# Add items one by one, like the buttons of a real cashier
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

size = "M"                                     # medium is the normal size
if latte_count:                                # 0 is falsy -> no question
    size = input("Latte size? (S/M/L): ").strip().upper()
    match size:
        case "S" | "SMALL":
            size = "S"
            latte_price = latte_price - 10
        case "L" | "LARGE":
            size = "L"
            if not has_card:                   # an if inside an if: a card gets L for free
                latte_price = latte_price + 15
        case _:                                # anything else -> medium
            size = "M"


# ---------- 5. The bill ----------
tea_total = tea_count * tea_price
latte_total = latte_count * latte_price
cake_total = cake_count * cake_price
special_total = special_count * special_price
total = tea_total + latte_total + cake_total + special_total

coupon_percent = 0                             # 3 tries for a coupon
for attempt in range(3):
    code = input("Coupon code (Enter = none): ").strip().upper()
    if not code:
        break                                  # no coupon -> stop asking
    if code == "CAPSULE5":
        coupon_percent = 5
        print("Coupon OK: 5% more off!")
        break                                  # found it -> stop asking
    print("Wrong code")
else:                                          # no break = 3 wrong codes
    print("No more tries")

if total >= 200:                               # the discount has rules now
    discount = total * discount_percent / 100
elif has_card:
    discount = total * card_percent / 100
else:
    discount = 0
discount = discount + total * coupon_percent / 100
to_pay = total - discount
stars = total // star_price                    # how many 50s fit?
next_star = star_price - total % star_price    # how much more for the next star

free_cookie = total >= 200 or has_card
vip = has_card and stars >= 5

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
    print(f"Latte ({size}) x{latte_count} = {latte_total} EGP")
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
print("Stars card:")                           # CHANGED 19: 2 rows x 5 boxes
for row in range(2):                           # CHANGED 19: outer loop = the rows
    for col in range(1, 6):                    # inner loop = the boxes in 1 row
        box = row * 5 + col                    # row 0: 1-5, row 1: 6-10
        if box <= stars:
            print("[x]", end=" ")
        else:
            print("[ ]", end=" ")
    print()                                    # new row
print(f"Spend {next_star} EGP more for 1 more star")
if free_cookie:                                # True -> do something
    print("+ a FREE cookie for you!")
if vip:
    print("You are a VIP :)")
print("-" * 30)
print(f"Thank you, {name}! See you soon :)")

for seconds in range(3, 0, -1):                # while -> for: 3, 2, 1
    print("Your order is ready in", seconds)
print("Your order is ready. Enjoy :)")
