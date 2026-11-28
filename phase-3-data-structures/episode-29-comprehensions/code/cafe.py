# ==================================================
#  Capsule Café  -  cafe.py
#  ONE file that grows. Every episode adds a few lines.
#
#  This is the file at the end of episode 29.
#  It starts from the file of episode 28.
#  Look for  # NEW 29  and  # CHANGED 29  to see what we added.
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
menu = {"tea": 20, "latte": 60, "cake": 85, "special": 75}     # ONE dict: name -> price
specials = ("Spanish Latte", "Hot Chocolate", "Mango Juice")    # a tuple - these never change
special = random.choice(specials)                               # pick 1 from the list
discount_percent = 10        # 10% off when you spend 200 EGP or more
card_percent = 5             # or 5% off with a Capsule card
star_price = 50              # every 50 EGP = 1 star

print("MENU")
for number, (item, price) in enumerate(menu.items(), start=1):   # items() = (key, value) pairs
    print(f"{number})", item.title(), price, "EGP", sep="\t")
cheapest_price, cheapest_name = min(zip(menu.values(), menu.keys()))   # (price, name) pairs
print(f"Cheapest: {cheapest_name.title()} ({cheapest_price} EGP)")
budget = [item.title() for item, price in menu.items() if price < 50]   # NEW 29: keep only some
print("Under 50 EGP:", ", ".join(budget))                               # NEW 29
print(f"Today's special: {special} {menu['special']} EGP")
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
    if item not in menu:                       # in = is it a key?
        print("  Not on the menu!")
        continue                               # skip the lines below, ask again
    order.append(item)                         # append() = add at the end
    print(f"  + 1 {item}")

cart = {item: order.count(item) for item in menu if item in order}   # CHANGED 29: a dict in 1 line



# ---------- 5. The bill ----------
total = sum([menu[item] * count for item, count in cart.items()])   # CHANGED 29: the loop in 1 line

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
labels = {"tea": "Tea", "latte": "Latte", "cake": "Cake", "special": special}
for item, count in cart.items():               # only what you ordered - no "x0"
    print(f"{labels[item]} x{count} = {menu[item] * count} EGP")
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
not_tried = set(menu) - set(order)             # set(menu) = a set of the keys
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
