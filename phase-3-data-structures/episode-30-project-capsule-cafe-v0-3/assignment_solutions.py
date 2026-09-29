"""Python in a Capsule - Assignment 3: DATA STRUCTURES
Solutions for the 10 mini projects.
Run the file and choose a project number."""

# ============================================================
# Project 01 - Favourite songs
# ============================================================
def project_01():
    songs = ["Song A", "Song B", "Song C", "Song D", "Song E"]
    print("first:", songs[0])
    print("last:", songs[-1])
    print("count:", len(songs))


# ============================================================
# Project 02 - Average grade
# ============================================================
def project_02():
    grades = []
    for i in range(4):
        grades.append(int(input("Grade: ")))
    print(grades)
    print("average:", sum(grades) / len(grades))


# ============================================================
# Project 03 - Unique words
# ============================================================
def project_03():
    words = input("Sentence: ").lower().split()
    print(sorted(set(words)))


# ============================================================
# Project 04 - Phone book lookup
# ============================================================
def project_04():
    book = {"sara": "01012345678", "omar": "01123456789", "mona": "01298765432"}
    name = input("Name: ").strip().lower()
    print(book.get(name, "not found"))


# ============================================================
# Project 05 - Squares
# ============================================================
def project_05():
    squares = [n ** 2 for n in range(1, 11)]
    print(squares)
    print([s for s in squares if s % 2 == 0])


# ============================================================
# Project 06 - Shopping list manager
# ============================================================
def project_06():
    items = []
    while True:
        cmd = input("> ").strip()
        if cmd == "add":
            items.append(input("  item: "))
        elif cmd == "remove":
            item = input("  item: ")
            if item in items:
                items.remove(item)
            else:
                print("  not in the list")
        elif cmd == "show":
            for n, item in enumerate(items, start=1):
                print(f"  {n}. {item}")
        elif cmd == "done":
            break


# ============================================================
# Project 07 - Class ranking
# ============================================================
def project_07():
    names = ["Sara", "Omar", "Mona", "Ali"]
    scores = [78, 91, 85, 60]
    pairs = sorted(zip(scores, names), reverse=True)
    for rank, (score, name) in enumerate(pairs, start=1):
        print(f"#{rank} {name:<5}{score}")
    print("average:", sum(scores) / len(scores))


# ============================================================
# Project 08 - Letter counter
# ============================================================
def project_08():
    word = input("Word: ").lower()
    count = {}
    for ch in word:
        count[ch] = count.get(ch, 0) + 1
    print(count)
    print("most common:", max(count, key=count.get))


# ============================================================
# Project 09 - The school library
# ============================================================
def project_09():
    books = [
        {"title": "Python Basics", "author": "A. Ali", "available": True},
        {"title": "Clean Code", "author": "R. Martin", "available": True},
        {"title": "The Alchemist", "author": "P. Coelho", "available": True},
    ]
    borrowed = {}
    print("available:", [b["title"] for b in books if b["available"]])
    title = input("Title: ").strip()
    student = input("Student: ").strip()
    for b in books:
        if b["title"] == title and b["available"]:
            b["available"] = False
            borrowed[title] = student
    print("borrowed:", borrowed)
    print("available:", [b["title"] for b in books if b["available"]])


# ============================================================
# Project 10 - End-of-day café report
# ============================================================
def project_10():
    MENU = {"latte": 60, "mocha": 65, "cookie": 30}
    orders = [("latte", 2), ("cookie", 3), ("latte", 4), ("mocha", 2), ("latte", 1), ("cookie", 1)]
    sold = {}
    for item, qty in orders:
        sold[item] = sold.get(item, 0) + qty
    income = {item: MENU[item] * qty for item, qty in sold.items()}
    for item in sold:
        print(f"{item:<10}{sold[item]:>3}{income[item]:>6}")
    print("best seller:", max(sold, key=sold.get))
    print("total:", sum(income.values()), "EGP")


if __name__ == "__main__":
    choice = input("Project number (1-10): ").strip().zfill(2)
    globals()[f"project_{choice}"]()
