# ==================================================
#  Capsule Café  -  cafe.py
#  ONE file that grows. Every episode adds a few lines.
#
#  This is the file at the end of episode 27.
#  It starts from the file of episode 26.
#  Look for  # NEW 27  and  # CHANGED 27  and  # REMOVED 27  to see what we added.
# ==================================================

import random                                  # ready-made tools for random things


# ---------- 1. The sign ----------
welcome = "Welcome to Capsule Café"
print("=" * 30)
print(f"{welcome:^30}")                  # ^30 puts it in the middle
print("=" * 30)
hours = ("8 AM", "12 AM")                # a tuple = fixed data, it never changes
opens, closes = hours                    # unpacking: 1 tuple -> 2 variables
print(f"Open daily: {opens} - {closes}")
print()


# ---------- 2. The menu ----------
menu = {"tea": 20, "latte": 60, "cake": 85, "special": 75}     # CHANGED 27: ONE dict: name -> price
specials = ("Spanish Latte", "Hot Chocolate", "Mango Juice")    # a tuple - these never change
special = random.choice(specials)                               # pick 1 from the list
# REMOVED 27: special_price - it lives in the menu dict now: menu["special"]
discount_percent = 10        # 10% off when you spend 200 EGP or more
card_percent = 5             # or 5% off with a Capsule card
star_price = 50              # every 50 EGP = 1 star
menu_names = ["Tea", "Latte", "Cake"]                  # one list for the names ...
menu_prices = [menu["tea"], menu["latte"], menu["cake"]]     # CHANGED 27: look up by NAME, not by position
# REMOVED 27: menu_words - "in" works on the menu dict too (it checks the keys)

print("MENU")
for number, (item, price) in enumerate(zip(menu_names, menu_prices), start=1):   # no more [i]
    print(f"{number})", item, price, "EGP", sep="\t")
cheapest_price, cheapest_name = min(zip(menu_prices, menu_names))   # unpack the pair
print(f"Cheapest: {cheapest_name} ({cheapest_price} EGP)")
print(f"Today's special: {special} {menu['special']} EGP")   # CHANGED 27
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
order = []                                     # ONE list instead of 4 counters
while True:                                    # forever ... until break
    item = input("Add (tea, latte, cake, special, undo or done): ").strip().lower()
    if item == "done":
        break                                  # leave the loop
    if item == "undo":                         # take out the last item
        if order:                              # an empty list is falsy
            print(f"  - 1 {order.pop()}")      # pop() = take out the last one
        continue
    if item not in menu:                       # CHANGED 27: in = is it a key?
        print("  Not on the menu!")
        continue                               # skip the lines below, ask again
    order.append(item)                         # append() = add at the end
    print(f"  + 1 {item}")

cart = {}                                      # NEW 27: item -> how many
for item in order:                             # NEW 27: the counting pattern
    cart[item] = cart.get(item, 0) + 1         # old count (or 0) + 1
tea_count = cart.get("tea", 0)                 # CHANGED 27: get() with a default - no crash
latte_count = cart.get("latte", 0)             # CHANGED 27
cake_count = cart.get("cake", 0)               # CHANGED 27
special_count = cart.get("special", 0)         # CHANGED 27



# ---------- 5. The bill ----------
tea_total = tea_count * menu["tea"]            # CHANGED 27
latte_total = latte_count * menu["latte"]      # CHANGED 27
cake_total = cake_count * menu["cake"]         # CHANGED 27
special_total = special_count * menu["special"]   # CHANGED 27
total = tea_total + latte_total + cake_total + special_total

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
print("Your order:", ", ".join(sorted(order)))   # sorted() = a NEW list, A -> Z
print("Different items:", len(set(order)))      # set() keeps each item once
lines = [                                      # a list of tuples (label, count, money)
    ("Tea", tea_count, tea_total),
    ("Latte", latte_count, latte_total),
    ("Cake", cake_count, cake_total),
    (special, special_count, special_total),
]
for label, count, money in lines:              # unpack each tuple in the for
    if count > 0:                              # no "x0" lines
        print(f"{label} x{count} = {money} EGP")
print("-" * 30)
print(f"Total: {total} EGP")
print(f"Discount: {discount:.2f} EGP")
print(f"To pay: {to_pay:.2f} EGP")
print(f"Paid: {paid:.2f} EGP")
print(f"Change: {change:.2f} EGP")
print("-" * 30)
star_word = "star" if stars == 1 else "stars"   # a one-line if
print(f"You got {stars} {star_word}")
print(f"Spend {next_star} EGP more for 1 more star")
if free_cookie:                                # True -> do something
    print("+ a FREE cookie for you!")
not_tried = set(menu) - set(order)             # CHANGED 27: set(menu) = a set of the keys
if not_tried:                                  # an empty set is falsy
    print("Try next time:", ", ".join(sorted(not_tried)))
if random.randint(1, 10) == 1:                 # 1 customer in 10 is lucky
    print("Lucky you: a FREE cake today!")
print("-" * 30)
print(f"Thank you, {name}! See you soon :)")

kitchen = order.copy()                         # a REAL copy for the kitchen
# kitchen = order  would be an ALIAS (2 names, 1 list): pop() would empty our order too!
while kitchen:                                 # until the kitchen list is empty
    item = kitchen.pop(0)                      # take out the FIRST item
    print(f"Making {item}... ({len(kitchen)} left)")
print("Your order still has", len(order), "items")   # the copy kept it safe
