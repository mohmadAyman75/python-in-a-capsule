"""Python in a Capsule - Assignment 2: CONTROL FLOW
Solutions for the 10 mini projects.
Run the file and choose a project number."""

# ============================================================
# Project 01 - Positive, negative or zero
# ============================================================
def project_01():
    n = float(input("Number: "))
    if n > 0:
        print("positive")
    elif n < 0:
        print("negative")
    else:
        print("zero")


# ============================================================
# Project 02 - Countdown
# ============================================================
def project_02():
    n = 5
    while n > 0:
        print(n)
        n -= 1
    print("Go!")


# ============================================================
# Project 03 - Times table
# ============================================================
def project_03():
    n = int(input("Number: "))
    for i in range(1, 11):
        print(n, "x", i, "=", n * i)


# ============================================================
# Project 04 - Count the vowels
# ============================================================
def project_04():
    word = input("Word: ").lower()
    count = 0
    for ch in word:
        if ch in "aeiou":
            count += 1
    print("vowels:", count)


# ============================================================
# Project 05 - Day name
# ============================================================
def project_05():
    day = input("Day (1-7): ")
    match day:
        case "1": print("Saturday")
        case "2": print("Sunday")
        case "3": print("Monday")
        case "4": print("Tuesday")
        case "5": print("Wednesday")
        case "6": print("Thursday")
        case "7": print("Friday")
        case _: print("invalid")


# ============================================================
# Project 06 - Grade calculator
# ============================================================
def project_06():
    score = input("Score: ")
    while not score.isdigit() or int(score) > 100:
        print("  0-100 please")
        score = input("Score: ")
    score = int(score)
    if score >= 85:
        print("Excellent")
    elif score >= 75:
        print("Very good")
    elif score >= 65:
        print("Good")
    elif score >= 50:
        print("Pass")
    else:
        print("Fail")


# ============================================================
# Project 07 - ATM PIN
# ============================================================
def project_07():
    for attempt in range(3):
        if input("PIN: ") == "2468":
            print("Welcome!")
            break
        print("Wrong PIN")
    else:
        print("Card blocked")


# ============================================================
# Project 08 - Star pyramid
# ============================================================
def project_08():
    h = int(input("Height: "))
    for row in range(1, h + 1):
        print(" " * (h - row) + "*" * (2 * row - 1))


# ============================================================
# Project 09 - The parking machine
# ============================================================
def project_09():
    cars = 0
    total = 0
    while True:
        minutes = int(input("Minutes (0 = close): "))
        if minutes == 0:
            break
        hours = (minutes + 59) // 60
        price = 10 + (hours - 1) * 5
        if input("Member? ").strip().lower() == "yes":
            price = price / 2
        print("  pay", price, "EGP")
        cars += 1
        total += price
    print("cars:", cars, "| total:", total, "EGP")


# ============================================================
# Project 10 - The café order screen
# ============================================================
def project_10():
    print("1) Espresso 45  2) Latte 60  3) Cheesecake 85  0) Done")
    subtotal = 0
    while True:
        choice = input("Choice: ")
        match choice:
            case "1": price = 45
            case "2": price = 60
            case "3": price = 85
            case "0": break
            case _:
                print("  not on the menu")
                continue
        qty = int(input("  qty: "))
        subtotal += price * qty
    discount = 10 if subtotal >= 200 else 0
    print("subtotal:", subtotal)
    print(f"discount: {discount}%")
    print("total:", subtotal * (100 - discount) / 100)


if __name__ == "__main__":
    choice = input("Project number (1-10): ").strip().zfill(2)
    globals()[f"project_{choice}"]()
