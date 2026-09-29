"""Python in a Capsule - Assignment 7: OBJECT-ORIENTED PROGRAMMING
Solutions for the 10 mini projects.
Run the file and choose a project number."""

import math

# ============================================================
# Project 01 - Student class
# ============================================================
def project_01():
    class Student:
        def __init__(self, name, grade):
            self.name = name
            self.grade = grade

    for s in [Student("Sara", 91), Student("Omar", 78)]:
        print(s.name, s.grade)


# ============================================================
# Project 02 - A method
# ============================================================
def project_02():
    class Student:
        def __init__(self, name, grade):
            self.name, self.grade = name, grade
        def passed(self):
            return self.grade >= 50

    for s in [Student("Sara", 91), Student("Ali", 40)]:
        print(s.name, s.passed())


# ============================================================
# Project 03 - Pretty print
# ============================================================
def project_03():
    class Book:
        def __init__(self, title, author):
            self.title, self.author = title, author
        def __str__(self):
            return f"{self.title} by {self.author}"

    print(Book("Clean Code", "R. Martin"))


# ============================================================
# Project 04 - Counter object
# ============================================================
def project_04():
    class Counter:
        def __init__(self):
            self.count = 0
        def click(self):
            self.count += 1
        def reset(self):
            self.count = 0

    c = Counter()
    for _ in range(3):
        c.click()
    print(c.count)
    c.reset()
    print(c.count)


# ============================================================
# Project 05 - Inheritance
# ============================================================
def project_05():
    class Person:
        def __init__(self, name):
            self.name = name
        def intro(self):
            return f"I'm {self.name}"

    class Teacher(Person):
        def __init__(self, name, subject):
            super().__init__(name)
            self.subject = subject
        def intro(self):
            return super().intro() + f", I teach {self.subject}"

    print(Person("Omar").intro())
    print(Teacher("Mona", "Math").intro())


# ============================================================
# Project 06 - Bank account
# ============================================================
def project_06():
    class BankAccount:
        def __init__(self, balance=0):
            self._balance = balance
        def deposit(self, amount):
            if amount <= 0:
                raise ValueError("deposit must be positive")
            self._balance += amount
        def withdraw(self, amount):
            if amount > self._balance:
                raise ValueError("not enough money")
            self._balance -= amount
        def balance(self):
            return self._balance

    acc = BankAccount(100)
    acc.deposit(50)
    print(acc.balance())
    try:
        acc.withdraw(500)
    except ValueError as e:
        print("refused:", e)
    print(acc.balance())


# ============================================================
# Project 07 - Shapes (polymorphism)
# ============================================================
def project_07():
    class Square:
        def __init__(self, side):
            self.side = side
        def area(self):
            return self.side ** 2
        def __str__(self):
            return f"Square({self.side})"

    class Circle:
        def __init__(self, r):
            self.r = r
        def area(self):
            return round(math.pi * self.r ** 2, 2)
        def __str__(self):
            return f"Circle({self.r})"

    class Rectangle:
        def __init__(self, w, h):
            self.w, self.h = w, h
        def area(self):
            return self.w * self.h
        def __str__(self):
            return f"Rectangle({self.w}x{self.h})"

    shapes = [Square(3), Circle(2), Rectangle(2, 5)]
    for s in shapes:
        print(f"{s}: {s.area()}")
    print("biggest:", max(shapes, key=lambda s: s.area()))


# ============================================================
# Project 08 - Sortable products
# ============================================================
def project_08():
    class Product:
        def __init__(self, name, price):
            self.name, self.price = name, price
        def __str__(self):
            return f"{self.name} {self.price}"
        def __eq__(self, other):
            return self.name == other.name
        def __lt__(self, other):
            return self.price < other.price

    items = [Product("Cake", 85), Product("Tea", 25), Product("Latte", 60)]
    print(" | ".join(str(p) for p in sorted(items)))
    print("same product:", Product("Latte", 60) == Product("Latte", 62))


# ============================================================
# Project 09 - The library system
# ============================================================
def project_09():
    class Book:
        def __init__(self, title):
            self.title = title
            self.is_borrowed = False

    class Member:
        LIMIT = 2
        def __init__(self, name):
            self.name = name
            self.books = []
        def borrow(self, book):
            if book.is_borrowed:
                raise ValueError(f"{book.title} is already borrowed")
            if len(self.books) >= Member.LIMIT:
                raise ValueError("limit reached")
            book.is_borrowed = True
            self.books.append(book)

    class Library:
        def __init__(self, titles):
            self.books = {t: Book(t) for t in titles}
        def available(self):
            return ", ".join(t for t, b in self.books.items() if not b.is_borrowed)

    lib = Library(["Python Basics", "Clean Code", "Dune"])
    sara, omar = Member("Sara"), Member("Omar")
    print("available:", lib.available())
    sara.borrow(lib.books["Clean Code"])
    print("Sara borrowed Clean Code")
    try:
        omar.borrow(lib.books["Clean Code"])
    except ValueError as e:
        print("Omar:", e)
    print("available:", lib.available())


# ============================================================
# Project 10 - The parking garage
# ============================================================
def project_10():
    class Vehicle:
        def __init__(self, plate, hours, member=False):
            self.plate, self.hours, self.member = plate, hours, member
        def rate(self):
            return 0
        def fee(self):
            fee = self.rate() * self.hours
            return fee * 0.8 if self.member else float(fee)
        def __str__(self):
            kind = type(self).__name__
            return f"{kind:<10}{self.plate:<9}{self.hours}h {self.fee():>6}"

    class Car(Vehicle):
        def rate(self):
            return 10

    class Motorbike(Vehicle):
        def rate(self):
            return 5

    garage = [Car("ABC-123", 3), Motorbike("XY-9", 2, member=True), Car("KLM-77", 1)]
    for v in garage:
        print(v)
    print("total:", sum(v.fee() for v in garage))


if __name__ == "__main__":
    choice = input("Project number (1-10): ").strip().zfill(2)
    globals()[f"project_{choice}"]()
