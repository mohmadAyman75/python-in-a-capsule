"""Python in a Capsule - Assignment 5: ERRORS & DEBUGGING
Solutions for the 10 mini projects.
Run the file and choose a project number."""

# ============================================================
# Project 01 - Safe division
# ============================================================
def project_01():
    a = float(input("a: "))
    b = float(input("b: "))
    try:
        print(a / b)
    except ZeroDivisionError:
        print("can't divide by zero")


# ============================================================
# Project 02 - Safe number
# ============================================================
def project_02():
    try:
        n = int(input("Number: "))
        print("double:", n * 2)
    except ValueError:
        print("not a number")


# ============================================================
# Project 03 - Safe lookup
# ============================================================
def project_03():
    prices = {"latte": 60, "tea": 25, "mocha": 65}
    item = input("Item: ").strip().lower()
    try:
        print(prices[item])
    except KeyError:
        print("not on the menu")


# ============================================================
# Project 04 - Read the message
# ============================================================
def project_04():
    try:
        int("12.5")
    except ValueError as e:
        print("problem:", e)


# ============================================================
# Project 05 - Always say goodbye
# ============================================================
def project_05():
    try:
        n = float(input("Number: "))
        print(100 / n)
    except (ValueError, ZeroDivisionError):
        print("bad number")
    finally:
        print("Goodbye!")


# ============================================================
# Project 06 - ask_float()
# ============================================================
def project_06():
    def ask_float(prompt, low=0, high=10000):
        while True:
            try:
                value = float(input(prompt))
            except ValueError:
                print("  numbers only")
                continue
            if low <= value <= high:
                return value
            print(f"  {low}-{high} please")

    price = ask_float("Price: ")
    discount = ask_float("Discount % (0-50): ", 0, 50)
    print("to pay:", price * (100 - discount) / 100)


# ============================================================
# Project 07 - Validate the national ID
# ============================================================
def project_07():
    def parse_id(nid):
        if len(nid) != 14 or not nid.isdigit():
            raise ValueError("must be 14 digits")
        if nid[0] not in "23":
            raise ValueError(f"unknown century {nid[0]}")
        month = int(nid[3:5])
        if not 1 <= month <= 12:
            raise ValueError(f"bad month {month}")
        return (1900 if nid[0] == "2" else 2000) + int(nid[1:3])

    for nid in ["29812251234571", "123", "90105151234567", "30113151234567"]:
        try:
            print(parse_id(nid))
        except ValueError as e:
            print("invalid:", e)


# ============================================================
# Project 08 - Find the bug
# ============================================================
def project_08():
    prices = [60, 45, 85]
    total = 0
    for p in prices:
        total += p           # the bug was: total = p
        print("DEBUG total =", total)
    print(round(total / len(prices), 2))


# ============================================================
# Project 09 - The crash-proof calculator
# ============================================================
def project_09():
    while True:
        line = input("> ").strip()
        if line == "q":
            break
        try:
            a, op, b = line.split()
            a, b = float(a), float(b)
            if op == "+":
                result = a + b
            elif op == "-":
                result = a - b
            elif op == "*":
                result = a * b
            elif op == "/":
                result = a / b
            else:
                raise ValueError(f"unknown operator {op}")
            print("  =", result)
        except ZeroDivisionError:
            print("  can't divide by zero")
        except ValueError as e:
            if "unknown operator" in str(e):
                print(" ", e)
            else:
                print("  format: a op b")


# ============================================================
# Project 10 - The ticket machine
# ============================================================
def project_10():
    PRICE = 80

    def buy(qty, seats_left):
        if qty < 1:
            raise ValueError("at least 1 ticket")
        if qty > 6:
            raise ValueError("max 6 per order")
        if qty > seats_left:
            raise ValueError(f"only {seats_left} seats left")
        return seats_left - qty

    seats = 20
    while True:
        answer = input("Tickets (0 = stop): ")
        if answer == "0":
            break
        try:
            qty = int(answer)
            seats = buy(qty, seats)
            print(f"  {qty * PRICE} EGP, {seats} seats left")
        except ValueError as e:
            if "invalid literal" in str(e):
                print("  numbers only")
            else:
                print(" ", e)


if __name__ == "__main__":
    choice = input("Project number (1-10): ").strip().zfill(2)
    globals()[f"project_{choice}"]()
