"""Capsule Café - cafe_menu.py: the menu, today's special and the discount rules."""   # NEW 41
import random

from tools import percent_of                   # NEW 41: import from OUR module

menu = {"tea": 20, "latte": 60, "cake": 85, "cookie": 30, "special": 75}
specials = ("Spanish Latte", "Hot Chocolate", "Mango Juice")
special = random.choice(specials)
discount_percent = 10        # 10% off when you spend 200 EGP or more
card_percent = 5             # or 5% off with a Capsule card
star_price = 50              # every 50 EGP = 1 star


def check_menu():                              # raise our own error
    """Stop the café if a price in the menu is wrong."""
    for item, price in menu.items():
        if price <= 0:
            raise ValueError(f"the price of {item} must be more than 0, not {price}")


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
