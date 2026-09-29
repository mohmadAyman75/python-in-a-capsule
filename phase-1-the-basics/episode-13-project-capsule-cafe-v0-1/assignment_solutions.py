"""Python in a Capsule - Assignment 1: THE BASICS
Solutions for the 10 mini projects.
Run the file and choose a project number."""

# ============================================================
# Project 01 - Business card
# ============================================================
def project_01():
    print("=" * 20)
    print("Sara Ahmed\nPython student\nTanta")
    print("=" * 20)


# ============================================================
# Project 02 - Next year
# ============================================================
def project_02():
    age = int(input("Age: "))
    print("Next year you will be", age + 1)


# ============================================================
# Project 03 - Minutes to hours
# ============================================================
def project_03():
    minutes = int(input("Minutes: "))
    print(minutes // 60, "h", minutes % 60, "min")


# ============================================================
# Project 04 - Initials
# ============================================================
def project_04():
    first = input("First name: ")
    last = input("Last name: ")
    print(first[0].upper() + "." + last[0].upper() + ".")


# ============================================================
# Project 05 - Even or odd?
# ============================================================
def project_05():
    n = int(input("Number: "))
    print("Even:", n % 2 == 0)


# ============================================================
# Project 06 - Tip calculator
# ============================================================
def project_06():
    bill = float(input("Bill: "))
    tip_percent = float(input("Tip %: "))
    people = int(input("People: "))
    tip = bill * tip_percent / 100
    total = bill + tip
    print(f"Tip:   {tip:>8.2f}")
    print(f"Total: {total:>8.2f}")
    print(f"Each:  {total / people:>8.2f}")


# ============================================================
# Project 07 - Password checker
# ============================================================
def project_07():
    pw = input("Password: ")
    long_enough = len(pw) >= 8
    has_capital = pw != pw.lower()
    not_only_letters = not pw.isalpha()
    print("long enough:", long_enough)
    print("has capital:", has_capital)
    print("has digit/symbol:", not_only_letters)
    print("STRONG:", long_enough and has_capital and not_only_letters)


# ============================================================
# Project 08 - Phone formatter
# ============================================================
def project_08():
    phone = input("Phone: ").strip()
    print("network:", phone[:3])
    print("formatted:", phone[:3], phone[3:7], phone[7:])
    print("hidden:", phone[:3] + "*" * 5 + phone[-3:])
    print("valid:", len(phone) == 11 and phone.isdigit())


# ============================================================
# Project 09 - The split-the-bill kiosk
# ============================================================
def project_09():
    item1 = input("Item 1: ").strip().title()
    price1 = float(input("  price: "))
    qty1 = int(input("  qty: "))
    item2 = input("Item 2: ").strip().title()
    price2 = float(input("  price: "))
    qty2 = int(input("  qty: "))
    friends = int(input("Friends: "))

    line1 = price1 * qty1
    line2 = price2 * qty2
    subtotal = line1 + line2
    service = subtotal * 12 / 100
    tax = subtotal * 14 / 100
    total = subtotal + service + tax

    print("-" * 24)
    print(f"{item1:<12}x{qty1:<3}{line1:>8.2f}")
    print(f"{item2:<12}x{qty2:<3}{line2:>8.2f}")
    print(f"{'Service 12%':<16}{service:>8.2f}")
    print(f"{'Tax 14%':<16}{tax:>8.2f}")
    print(f"{'TOTAL':<16}{total:>8.2f}")
    print(f"{'Each pays':<16}{total / friends:>8.2f}")


# ============================================================
# Project 10 - The ID card reader
# ============================================================
def project_10():
    nid = input("National ID: ").strip()
    year = 2000 + int(nid[1:3])
    month = nid[3:5]
    day = nid[5:7]
    age = 2026 - year
    print(f"born: {day}/{month}/{year}")
    print("age:", age)
    print("male:", int(nid[12]) % 2 == 1)
    print("adult:", age >= 18)


if __name__ == "__main__":
    choice = input("Project number (1-10): ").strip().zfill(2)
    globals()[f"project_{choice}"]()
