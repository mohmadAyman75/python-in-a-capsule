# ==================================================
#  Capsule Café  -  cafe.py
#  ONE file that grows. Every episode adds a few lines.
#
#  This is the file at the end of episode 36.
#  It starts from the file of episode 35.
#  Look for  # NEW 36  and  # CHANGED 36  to see what we added.
# ==================================================

import random                                  # ready-made tools for random things


# ---------- 0. Tools ----------
# A function = a named block of code. "def" makes it, name() runs it.
def print_line(char="-", width=30):            # default values
    """Print a line: char, width times."""
    print(char * width)


def percent_of(amount, percent):               # + a docstring
    """Return percent % of amount: percent_of(200, 10) -> 20.0"""
    return amount * percent / 100              # ... the result out (return)


def ask_yes(question):
    """Ask a yes/no question. Return True for yes."""
    return input(question).strip().lower() == "yes"


def add_items(order, *items):                  # *items = any number of items
    """Add every item to the order list."""
    for item in items:                         # items is a tuple
        order.append(item)
    print(f"  + {', '.join(items)}")


def show_info(**info):                         # **info = any named values
    """Print every name: value pair on its own line."""
    for key, value in info.items():            # info is a dict
        print(f"{key.title()}: {value}")


def make_cart(order):                          # data goes IN as a parameter ...
    """Return a dict item -> how many, in the menu order."""
    return {item: order.count(item) for item in menu if item in order}   # ... and OUT with return


def cart_total(cart):
    """Return the money for everything in the cart."""
    return sum([menu[item] * count for item, count in cart.items()])


def discount_for(total, has_card):             # it reads the settings, never changes them
    """Return the discount in EGP (the rules of episode 14)."""
    if total >= 200:
        return percent_of(total, discount_percent)
    if has_card:
        return percent_of(total, card_percent)
    return 0                                   # return stops the function: no else needed


def undo(order):
    """Take out the last item."""
    if order:                                  # an empty list is falsy
        print(f"  - 1 {order.pop()}")


def combo(order):
    """Latte + cake in 1 word."""
    add_items(order, "latte", "cake")


def show_cart(order):
    """Print the cart so far."""
    for item, count in make_cart(order).items():
        print(f"  {count} x {item}")


def countdown(seconds):                        # NEW 36: a function that calls itself
    """Count down to 0, then say the order is ready."""
    if seconds == 0:                           # 1) the base case: stop here
        print("Your order is ready. Enjoy :)")
        return
    print("Your order is ready in", seconds)
    countdown(seconds - 1)                     # 2) call itself with a smaller number


# ---------- 1. The sign ----------
welcome = "Welcome to Capsule Café"
print_line("=")                          # the same function, another char
print(f"{welcome:^30}")                  # ^30 puts it in the middle
print_line("=")                          # the same function, another char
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
cheapest = min(menu, key=menu.get)             # key = a function that gives the price
print(f"Cheapest: {cheapest.title()} ({menu[cheapest]} EGP)")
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
commands = {"undo": undo, "combo": combo, "cart": show_cart}   # a dict of FUNCTIONS (no ())
print("Add:", ", ".join(menu), "- or: 2 latte, combo, cart, undo, done")
while True:                                    # forever ... until break
    item = input("Add: ").strip().lower()
    if item == "done":
        break                                  # leave the loop
    if item in commands:                       # undo, combo or cart
        commands[item](order)                  # pick the function, then call it
        continue
    how_many = 1                               # "2 latte" -> 2 lattes
    parts = item.split()                       # "2 latte" -> ["2", "latte"]
    if len(parts) == 2 and parts[0].isdigit():
        how_many, item = int(parts[0]), parts[1]
    if item not in menu:                       # in = is it a key?
        print("  Not on the menu!")
        continue                               # skip the lines below, ask again
    add_items(order, *([item] * how_many))     # * spreads the list into items

cart = make_cart(order)


# ---------- 5. The bill ----------
total = cart_total(cart)

discount = discount_for(total, has_card)       # the rules live in 1 function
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
show_info(name=name, card=has_card, items=len(order))   # named values -> a dict
print("Your order:", ", ".join(map(str.title, sorted(order))))   # map() = do it to every item
labels = {"special": special}                  # only the names that are different
biggest_first = sorted(cart.items(), key=lambda pair: menu[pair[0]] * pair[1], reverse=True)
for item, count in biggest_first:              # the most money first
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
print_line(char="=")                           # a keyword argument
print(f"Thank you, {name}! See you soon :)")
countdown(3)                                   # NEW 36: while (16) -> for (17) -> recursion (36)
