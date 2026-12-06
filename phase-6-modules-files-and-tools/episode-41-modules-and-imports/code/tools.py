"""Capsule Café - tools.py: small helpers that know nothing about the café."""   # NEW 41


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


if __name__ == "__main__":                     # NEW 41: runs only when you run tools.py itself
    print("percent_of(200, 10) ->", percent_of(200, 10))
    print_line()
