"""Python in a Capsule - Assignment 6: MODULES, FILES & TOOLS
Solutions for the 10 mini projects.
Run the file and choose a project number."""

from datetime import date
import math
import json
import csv
import random
import string
from datetime import datetime

# ============================================================
# Project 01 - Days to exam
# ============================================================
def project_01():
    print("days left:", (date(2026, 12, 20) - date(2026, 9, 24)).days)


# ============================================================
# Project 02 - Tables needed
# ============================================================
def project_02():
    print("tables:", math.ceil(23 / 4))


# ============================================================
# Project 03 - My diary
# ============================================================
def project_03():
    line = input("Today: ")
    with open("diary.txt", "a", encoding="utf-8") as f:
        f.write(line + "\n")
    with open("diary.txt", encoding="utf-8") as f:
        print(f.read().strip())


# ============================================================
# Project 04 - Line counter
# ============================================================
def project_04():
    with open("notes.txt", "w", encoding="utf-8") as f:
        f.write("python is fun\nfiles stay\nram forgets\n")
    with open("notes.txt", encoding="utf-8") as f:
        lines = f.readlines()
    print("lines:", len(lines))
    print("words:", sum(len(l.split()) for l in lines))


# ============================================================
# Project 05 - Save my profile
# ============================================================
def project_05():
    profile = {"name": "Sara", "city": "Tanta", "drink": "Latte"}
    with open("profile.json", "w", encoding="utf-8") as f:
        json.dump(profile, f)
    with open("profile.json", encoding="utf-8") as f:
        print(json.load(f)["drink"])


# ============================================================
# Project 06 - Contacts book (JSON)
# ============================================================
def project_06():
    def load():
        try:
            with open("contacts.json", encoding="utf-8") as f:
                return json.load(f)
        except FileNotFoundError:
            return []

    def save(contacts):
        with open("contacts.json", "w", encoding="utf-8") as f:
            json.dump(contacts, f, indent=2)

    contacts = load()
    contacts.append({"name": input("Name: ").title(), "phone": input("Phone: ")})
    save(contacts)
    print(len(contacts), "contact(s)")
    for c in sorted(contacts, key=lambda c: c["name"]):
        print(c["name"], c["phone"])


# ============================================================
# Project 07 - Grades to CSV
# ============================================================
def project_07():
    grades = {"Sara": 78, "Omar": 91, "Mona": 85}
    with open("grades.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(["name", "grade"])
        w.writerows(grades.items())
    total = 0
    with open("grades.csv", encoding="utf-8") as f:
        rows = list(csv.DictReader(f))
    for r in rows:
        print(f"{r['name']},{r['grade']}")
        total += int(r["grade"])
    print("average:", round(total / len(rows), 2))


# ============================================================
# Project 08 - Password generator
# ============================================================
def project_08():
    def make_password(length=10):
        chars = string.ascii_letters + string.digits
        return "".join(random.choice(chars) for _ in range(length))

    for n in [10, 10, 16]:
        print(len(make_password(n)))


# ============================================================
# Project 09 - The gym check-in log
# ============================================================
def project_09():
    while (name := input("Name (q = quit): ").strip().lower()) != "q":
        time = datetime(2026, 9, 24, 18, 0).strftime("%H:%M")   # use datetime.now() for real
        with open("checkins.csv", "a", newline="", encoding="utf-8") as f:
            csv.writer(f).writerow([time, name])

    visits = {}
    with open("checkins.csv", encoding="utf-8") as f:
        for time, name in csv.reader(f):
            visits[name] = visits.get(name, 0) + 1

    report = sorted(visits.items(), key=lambda kv: kv[1], reverse=True)
    with open("report.csv", "w", newline="", encoding="utf-8") as f:
        csv.writer(f).writerows(report)
    for name, count in report:
        print(f"{name},{count}")


# ============================================================
# Project 10 - Café menu from a file
# ============================================================
def project_10():
    def load(path, default):
        try:
            with open(path, encoding="utf-8") as f:
                return json.load(f)
        except FileNotFoundError:
            return default

    def save(path, data):
        with open(path, "w", encoding="utf-8") as f:
            json.dump(data, f, indent=2)

    menu = load("menu.json", None)
    if menu is None:
        menu = {"latte": 60, "mocha": 65, "cookie": 30}
        save("menu.json", menu)

    items = []
    while (item := input("Item: ").strip().lower()):
        if item in menu:
            items.append(item)
        else:
            print("  not on the menu")
    total = sum(menu[i] for i in items)
    orders = load("orders.json", [])
    orders.append({"items": items, "total": total})
    save("orders.json", orders)
    print("total:", total)
    print("orders saved:", len(orders))


if __name__ == "__main__":
    choice = input("Project number (1-10): ").strip().zfill(2)
    globals()[f"project_{choice}"]()
