"""Python in a Capsule - Assignment 8: PRO TOOLS
Solutions for the 10 mini projects.
Run the file and choose a project number."""

from dataclasses import dataclass
import time
from dataclasses import dataclass, field

# ============================================================
# Project 01 - Even generator
# ============================================================
def project_01():
    def evens(n):
        for i in range(0, n + 1, 2):
            yield i

    print(*evens(10))


# ============================================================
# Project 02 - Multiplier factory
# ============================================================
def project_02():
    def make_multiplier(n):
        def multiply(x):
            return x * n
        return multiply

    double, triple = make_multiplier(2), make_multiplier(3)
    print(double(7))
    print(triple(7))


# ============================================================
# Project 03 - Call counter decorator
# ============================================================
def project_03():
    def count_calls(func):
        calls = 0
        def wrapper(*args, **kwargs):
            nonlocal calls
            calls += 1
            print(f"call #{calls}")
            return func(*args, **kwargs)
        return wrapper

    @count_calls
    def hello():
        pass

    for _ in range(3):
        hello()


# ============================================================
# Project 04 - Typed function
# ============================================================
def project_04():
    def line_total(price: float, qty: int) -> float:
        return float(price * qty)

    print(line_total(60, 2))
    print(line_total(85, 1))


# ============================================================
# Project 05 - Student dataclass
# ============================================================
def project_05():
    @dataclass
    class Student:
        name: str
        grade: int

    print(Student("Sara", 91))
    print(Student("Sara", 91) == Student("Sara", 91))


# ============================================================
# Project 06 - Word stream
# ============================================================
def project_06():
    with open("story.txt", "w", encoding="utf-8") as f:
        f.write("python makes files easy\ngenerators save memory\n")

    def words(path):
        with open(path, encoding="utf-8") as f:
            for line in f:
                for w in line.split():
                    yield w

    print("long words:", sum(1 for w in words("story.txt") if len(w) > 4))


# ============================================================
# Project 07 - @only_positive
# ============================================================
def project_07():
    def only_positive(func):
        def wrapper(*args):
            for a in args:
                if a < 0:
                    raise ValueError(f"negative argument {a}")
            return func(*args)
        return wrapper

    @only_positive
    def area(w, h):
        return w * h

    print(area(3, 4))
    try:
        area(-3, 4)
    except ValueError as e:
        print("error:", e)


# ============================================================
# Project 08 - Test it yourself
# ============================================================
def project_08():
    def is_palindrome(word: str) -> bool:
        word = word.lower()
        return word == word[::-1]

    def test_palindromes():
        assert is_palindrome("level")
        assert is_palindrome("Radar")
        assert not is_palindrome("latte")
        assert is_palindrome("")

    test_palindromes()
    print("all tests passed")


# ============================================================
# Project 09 - The order-number machine
# ============================================================
def project_09():
    def order_numbers():
        n = 1
        while True:
            yield f"#{n:04}"
            n += 1

    def timer(func):
        def wrapper(*args):
            start = time.perf_counter()
            result = func(*args)
            _ = time.perf_counter() - start      # print it to see the seconds
            print("finished", func.__name__)
            return result
        return wrapper

    @timer
    def take_tickets(gen, n):
        return [next(gen) for _ in range(n)]

    gen = order_numbers()
    first = [next(gen) for _ in range(3)]
    print(*first)
    rest = take_tickets(gen, 997)
    print(rest[-1])


# ============================================================
# Project 10 - The tested pricing module
# ============================================================
def project_10():
    @dataclass
    class Item:
        name: str
        price: int

    @dataclass
    class Order:
        items: list = field(default_factory=list)

        def total(self) -> float:
            subtotal = sum(i.price for i in self.items)
            return subtotal * 0.9 if subtotal >= 200 else float(subtotal)

    def test_empty():
        assert Order().total() == 0

    def test_small():
        assert Order([Item("latte", 60)]).total() == 60

    def test_big():
        assert Order([Item("cake", 85)] * 3).total() == 229.5

    tests = [test_empty, test_small, test_big]
    passed = 0
    for t in tests:
        t()
        passed += 1
        print(t.__name__, "ok")
    print(f"{passed}/{len(tests)} passed")


if __name__ == "__main__":
    choice = input("Project number (1-10): ").strip().zfill(2)
    globals()[f"project_{choice}"]()
