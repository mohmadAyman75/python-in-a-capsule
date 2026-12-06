# ==================================================
#  Capsule Café v0.5  -  cafe.py
#  ONE file that grows. Every episode adds a few lines.
#
#  This is the file at the end of episode 40 (end of phase 5).
#  It starts from the file of episode 39.
#  Look for  # NEW 40  and  # CHANGED 40  and  # REMOVED 40  to see what we added:
#    - it never crashes: money, quantities 1-20, unknown items, Ctrl+C
#    - clean up: the DEBUG prints - the VS Code debugger does that job
# ==================================================

import random                                  # ready-made tools for random things


# ---------- Tools ----------
def print_line(char="-", width=30):
    """Print a line: char, width times."""
    print(char * width)


def percent_of(amount, percent):
    """Return percent % of amount: percent_of(200, 10) -> 20.0"""
    return amount * percent / 100


def ask_yes(question):
    """Ask a yes/no question. Return True for yes."""
    return input(question).strip().lower() == "yes"


def ask_money(question):                       # no crash on "abc"
    """Ask until the answer is a number like 150 or 99.5. Return it as a float."""
    while True:
        try:                                   # try the risky line
            money = float(input(question))
        except ValueError:                     # it failed -> say why, ask again
            print("  Please type a number, like 150 or 99.5")
        else:                                  # it worked -> give it back
            return money


def add_items(order, *items):                  # *items = any number of items
    """Add every item to the order list."""
    for item in items:
        order.append(item)
    print(f"  + {', '.join(items)}")


def make_cart(order):
    """Return a dict item -> how many, in the menu order."""
    return {item: order.count(item) for item in menu if item in order}


def cart_total(cart):
    """Return the money for everything in the cart."""
    return sum([menu[item] * count for item, count in cart.items()])


def discount_for(total, has_card):
    """Return the discount in EGP (the rules of episode 14)."""
    if total >= 200:
        return percent_of(total, discount_percent)
    if has_card:
        return percent_of(total, card_percent)
    return 0


def undo(order):
    """Take out the last item."""
    if order:
        print(f"  - 1 {order.pop()}")


def show_cart(order):
    """Print the cart so far."""
    for item, count in make_cart(order).items():
        print(f"  {count} x {item}")


# ---------- Settings ----------
menu = {"tea": 20, "latte": 60, "cake": 85, "cookie": 30, "special": 75}
specials = ("Spanish Latte", "Hot Chocolate", "Mango Juice")
special = random.choice(specials)
discount_percent = 10        # 10% off when you spend 200 EGP or more
card_percent = 5             # or 5% off with a Capsule card
star_price = 50              # every 50 EGP = 1 star
# REMOVED 40: DEBUG - the VS Code debugger shows the values without extra prints
commands = {"undo": undo, "cart": show_cart}   # a dict of functions


# ---------- The café, part by part ----------
def check_menu():                              # raise our own error
    """Stop the café if a price in the menu is wrong."""
    for item, price in menu.items():
        if price <= 0:
            raise ValueError(f"the price of {item} must be more than 0, not {price}")


def show_sign():                               # part 1 is a function now
    """Print the café sign."""
    welcome = "Welcome to Capsule Café"
    print_line("=")
    print(f"{welcome:^30}")
    print_line("=")
    hours = ("8 AM", "12 AM")
    opens, closes = hours
    print(f"Open daily: {opens} - {closes}")
    print()


def show_menu():
    """Print the menu and today's offers."""
    print("MENU")
    for number, (item, price) in enumerate(menu.items(), start=1):
        print(f"{number})", item.title(), price, "EGP", sep="\t")
    cheapest = min(menu, key=menu.get)
    print(f"Cheapest: {cheapest.title()} ({menu[cheapest]} EGP)")
    print(f"Today's special: {special} {menu['special']} EGP")
    print(f"Spend 200 EGP or more: {discount_percent}% off!")
    print(f"Capsule card: {card_percent}% off")
    print()


def say_hello():
    """Ask the name and the card. Return (name, has_card)."""
    name = input("Your name (Enter to skip): ").strip().title()
    if not name:
        name = "Guest"
    print("Hi", name, "- what would you like?")
    has_card = ask_yes("Do you have a Capsule card? (yes/no): ")
    return name, has_card                      # 2 values -> 1 tuple


def take_order():
    """Ask for items until done. Return the order list."""
    order = []
    print("Add:", ", ".join(menu), "- or: 2 latte, cart, undo, done")
    while True:
        item = input("Add: ").strip().lower()
        if item == "done":
            break
        if item in commands:                   # undo or cart
            commands[item](order)
            continue
        how_many = 1                           # "2 latte" -> 2 lattes
        parts = item.split()
        if len(parts) == 2 and parts[0].isdigit():
            how_many, item = int(parts[0]), parts[1]
        if not 1 <= how_many <= 20:            # NEW 40: 99 lattes? no
            print("  From 1 to 20, please")
            continue
        if item not in menu:
            print("  Not on the menu! We have:", ", ".join(menu))   # CHANGED 40
            continue
        add_items(order, *([item] * how_many))
    return order


def make_bill(cart, has_card):                 # CHANGED 40: no DEBUG print any more
    """Do the math. Return a dict with every number of the bill."""
    total = cart_total(cart)
    discount = discount_for(total, has_card)
    print(f"Total: {total} EGP")
    print(f"To pay: {total - discount:.2f} EGP")
    return {
        "total": total,
        "discount": discount,
        "to_pay": total - discount,
        "stars": total // star_price,                     # how many 50s fit?
        "next_star": star_price - total % star_price,     # how much more for the next star
        "free_cookie": total >= 200 or has_card,
    }


def pay(to_pay):
    """Take the money until it is enough. Return (paid, change)."""
    paid = ask_money("You pay: ")
    while paid < to_pay:
        print(f"You need {to_pay - paid:.2f} EGP more!")
        paid = paid + ask_money("Add: ")
    return paid, paid - to_pay


def print_receipt(name, order, cart, bill, paid, change):
    """Print the whole receipt."""
    print()
    print_line()
    print(f"Order for {name}")
    print("Your order:", ", ".join(map(str.title, sorted(order))))
    labels = {"special": special}
    biggest_first = sorted(cart.items(), key=lambda pair: menu[pair[0]] * pair[1], reverse=True)
    for item, count in biggest_first:          # the most money first
        print(f"{labels.get(item, item.title())} x{count} = {menu[item] * count} EGP")
    print_line()
    print(f"Total: {bill['total']} EGP")
    print(f"Discount: {bill['discount']:.2f} EGP")
    print(f"To pay: {bill['to_pay']:.2f} EGP")
    print(f"Paid: {paid:.2f} EGP")
    print(f"Change: {change:.2f} EGP")
    print_line()
    star_word = "star" if bill["stars"] == 1 else "stars"
    print(f"You got {bill['stars']} {star_word}")
    print(f"Spend {bill['next_star']} EGP more for 1 more star")
    if bill["free_cookie"]:
        print("+ a FREE cookie for you!")
    if random.randint(1, 10) == 1:             # 1 customer in 10 is lucky
        print("Lucky you: a FREE cake today!")
    print_line(char="=")
    print(f"Thank you, {name}! See you soon :)")


# ---------- main: the whole café in 10 lines ----------
def main():                                    # read main() and you know the whole café
    """Serve 1 customer, from hello to the receipt."""
    check_menu()                               # a wrong price stops us here
    try:
        show_sign()
        show_menu()
        name, has_card = say_hello()
        order = take_order()
        cart = make_cart(order)
        bill = make_bill(cart, has_card)
        paid, change = pay(bill["to_pay"])
        print_receipt(name, order, cart, bill, paid, change)
    except KeyboardInterrupt:                  # Ctrl+C -> a friendly goodbye
        print("\nOK, see you next time!")
    except Exception as e:                     # NEW 40: the last safety net
        print("Sorry, something went wrong:", e)


main()                                         # 1 call starts everything
