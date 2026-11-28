# ==================================================
#  Capsule Café  -  cafe.py
#  ONE file that grows. Every episode adds a few lines.
#
#  This is the file at the end of episode 32.
#  It starts from the file of episode 31.
#  Look for  # NEW 32  and  # CHANGED 32  to see what we added.
# ==================================================

import random                                  # ready-made tools for random things


# ---------- 0. Tools ----------
# A function = a named block of code. "def" makes it, name() runs it.
def print_line(char="-", width=30):            # CHANGED 32: default values
    """Print a line: char, width times."""
    print(char * width)


def percent_of(amount, percent):               # CHANGED 32: + a docstring
    """Return percent % of amount: percent_of(200, 10) -> 20.0"""
    return amount * percent / 100              # ... the result out (return)


def ask_yes(question):
    """Ask a yes/no question. Return True for yes."""
    return input(question).strip().lower() == "yes"


# ---------- 1. The sign ----------
welcome = "Welcome to Capsule Café"
print_line("=")                          # CHANGED 32: the same function, another char
print(f"{welcome:^30}")                  # ^30 puts it in the middle
print_line("=")                          # CHANGED 32: the same function, another char
hours = ("8 AM", "12 AM")                # a tuple = fixed data, it never changes
opens, closes = hours                    # unpacking: 1 tuple -> 2 variables
print(f"Open daily: {opens} - {closes}")
print()


# ---------- 2. The menu ----------
menu = {"tea": 20, "latte": 60, "cake": 85, "cookie": 30, "special": 75}   # + cookie in ONE place
specials = ("Spanish Latte", "Hot Chocolate", "Mango Juice")    # a tuple - these never change
special = random.choice(specials)                               # pick 1 from the list
discount_percent = 10        # 10% off when you spend 200 EGP or more
card_percent = 5             # or 5% off with a Capsule card
star_price = 50              # every 50 EGP = 1 star

print("MENU")
for number, (item, price) in enumerate(menu.items(), start=1):   # items() = (key, value) pairs
    print(f"{number})", item.title(), price, "EGP", sep="\t")
print(f"Today's special: {special} {menu['special']} EGP")
print(f"Spend 200 EGP or more: {discount_percent}% off!")
print(f"Capsule card: {card_percent}% off")
print()


# ---------- 3. Hello ----------
name = input("Your name (Enter to skip): ").strip().title()
if not name:                                   # empty text "" is falsy
    name = "Guest"
print("Hi", name, "- what would you like?")
has_card = ask_yes("Do you have a Capsule card? (yes/no): ")   # ... then call it


# ---------- 4. The order ----------
order = []                                     # ONE list instead of 4 counters
print("Add:", ", ".join(menu), "- or: 2 latte, cart, undo, done")   # the menu writes this line
while True:                                    # forever ... until break
    item = input("Add: ").strip().lower()
    if item == "done":
        break                                  # leave the loop
    if item == "undo":                         # take out the last item
        if order:                              # an empty list is falsy
            print(f"  - 1 {order.pop()}")      # pop() = take out the last one
        continue
    if item == "cart":                         # show the cart so far
        for thing in menu:
            if thing in order:
                print(f"  {order.count(thing)} x {thing}")
        continue
    how_many = 1                               # "2 latte" -> 2 lattes
    parts = item.split()                       # "2 latte" -> ["2", "latte"]
    if len(parts) == 2 and parts[0].isdigit():
        how_many, item = int(parts[0]), parts[1]
    if item not in menu:                       # in = is it a key?
        print("  Not on the menu!")
        continue                               # skip the lines below, ask again
    order.extend([item] * how_many)            # extend() adds many at once
    print(f"  + {how_many} {item}")

cart = {item: order.count(item) for item in menu if item in order}   # a dict in 1 line


# ---------- 5. The bill ----------
total = sum([menu[item] * count for item, count in cart.items()])   # the loop in 1 line

if total >= 200:                               # the discount has rules now
    discount = percent_of(total, discount_percent)
elif has_card:
    discount = percent_of(total, card_percent)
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
print_line()
print(f"Order for {name}")
print("Your order:", ", ".join(sorted(order)))   # sorted() = a NEW list, A -> Z
labels = {"special": special}                  # only the names that are different
for item, count in cart.items():               # only what you ordered - no "x0"
    print(f"{labels.get(item, item.title())} x{count} = {menu[item] * count} EGP")
print_line()
print(f"Total: {total} EGP")
print(f"Discount: {discount:.2f} EGP")
print(f"To pay: {to_pay:.2f} EGP")
print(f"Paid: {paid:.2f} EGP")
print(f"Change: {change:.2f} EGP")
print_line()
star_word = "star" if stars == 1 else "stars"   # a one-line if
print(f"You got {stars} {star_word}")
print(f"Spend {next_star} EGP more for 1 more star")
if free_cookie:                                # True -> do something
    print("+ a FREE cookie for you!")
if random.randint(1, 10) == 1:                 # 1 customer in 10 is lucky
    print("Lucky you: a FREE cake today!")
print_line(char="=")                           # CHANGED 32: a keyword argument
print(f"Thank you, {name}! See you soon :)")
