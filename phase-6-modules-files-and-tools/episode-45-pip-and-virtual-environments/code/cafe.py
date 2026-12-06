# ==================================================
#  Capsule Café  -  cafe.py
#  ONE file that grows. Every episode adds a few lines.
#
#  This is the file at the end of episode 45.
#  It starts from the file of episode 44.
#  Look for  # NEW 45  and  # CHANGED 45  to see what we added:
#    - no new Python lines: this episode is about tools
#    - see requirements.txt - the café needs no extra packages
# ==================================================

import random                                  # ready-made tools for random things
from datetime import datetime, timedelta       # dates and times

from tools import print_line, ask_yes, ask_money          # import from OUR files
from cafe_menu import (menu, special, star_price, check_menu, show_menu,
                       make_cart, cart_total, discount_for)
from order import take_order
from storage import save_order, count_orders, export_report


# ---------- The café, part by part ----------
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


def say_hello():
    """Ask the name and the card. Return (name, has_card)."""
    name = input("Your name (Enter to skip): ").strip().title()
    if not name:
        name = "Guest"
    print("Hi", name, "- what would you like?")
    has_card = ask_yes("Do you have a Capsule card? (yes/no): ")
    return name, has_card                      # 2 values -> 1 tuple


def make_bill(cart, has_card):                 # no DEBUG print any more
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
    now = datetime.now()                       # the date and time right now
    print("Time:", now.strftime("%d/%m/%Y %H:%M"))
    ready = now + timedelta(minutes=10)        # 10 minutes from now
    print("Ready at:", ready.strftime("%H:%M"))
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
        print("Orders so far:", count_orders())   # read the file
        show_menu()
        name, has_card = say_hello()
        order = take_order()
        cart = make_cart(order)
        bill = make_bill(cart, has_card)
        paid, change = pay(bill["to_pay"])
        print_receipt(name, order, cart, bill, paid, change)
        save_order({                           # a dict -> JSON
            "time": datetime.now().strftime("%d/%m/%Y %H:%M"),
            "name": name,
            "cart": cart,
            "to_pay": round(bill["to_pay"], 2),
        })
        print("Sold so far:", export_report(), "-> report.csv")
    except KeyboardInterrupt:                  # Ctrl+C -> a friendly goodbye
        print("\nOK, see you next time!")
    except Exception as e:                     # the last safety net
        print("Sorry, something went wrong:", e)


if __name__ == "__main__":                     # run main() only when you run cafe.py
    main()
