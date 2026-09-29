"""Python in a Capsule - Assignment 4: FUNCTIONS
Solutions for the 10 mini projects.
Run the file and choose a project number."""

# ============================================================
# Project 01 - Celsius to Fahrenheit
# ============================================================
def project_01():
    def c_to_f(c):
        return c * 9 / 5 + 32

    print(c_to_f(0))
    print(c_to_f(25))
    print(c_to_f(100))


# ============================================================
# Project 02 - Is it even?
# ============================================================
def project_02():
    def is_even(n):
        return n % 2 == 0

    print(is_even(4))
    print(is_even(7))


# ============================================================
# Project 03 - Greeting with a default
# ============================================================
def project_03():
    def greet(name, lang="en"):
        word = "Ahlan" if lang == "ar" else "Hello"
        return f"{word}, {name}"

    print(greet("Sara"))
    print(greet("Omar", lang="ar"))


# ============================================================
# Project 04 - Average of anything
# ============================================================
def project_04():
    def average(*nums):
        if not nums:
            return 0
        return sum(nums) / len(nums)

    print(average(10, 20, 30))
    print(average())


# ============================================================
# Project 05 - Longest word
# ============================================================
def project_05():
    words = ["latte", "tea", "mocha", "cheesecake"]
    print("longest:", max(words, key=len))
    print(sorted(words, key=lambda w: w[-1]))


# ============================================================
# Project 06 - Safe number input
# ============================================================
def project_06():
    def ask_int(prompt, low, high):
        while True:
            answer = input(prompt)
            if not answer.isdigit():
                print("  numbers only")
            elif not low <= int(answer) <= high:
                print(f"  between {low} and {high}")
            else:
                return int(answer)

    age = ask_int("Age (1-100): ", 1, 100)
    cups = ask_int("Cups (1-10): ", 1, 10)
    print(age, cups)


# ============================================================
# Project 07 - Text statistics
# ============================================================
def project_07():
    def count_words(text):
        return len(text.split())

    def count_vowels(text):
        return sum([1 for ch in text.lower() if ch in "aeiou"])

    def longest_word(text):
        return max(text.split(), key=len)

    def report(text):
        print("words:", count_words(text))
        print("vowels:", count_vowels(text))
        print("longest:", longest_word(text))

    report("I love programming with Python")


# ============================================================
# Project 08 - Power and digits (recursion)
# ============================================================
def project_08():
    def power(base, exp):
        if exp == 0:
            return 1
        return base * power(base, exp - 1)

    def sum_digits(n):
        if n < 10:
            return n
        return n % 10 + sum_digits(n // 10)

    print(power(2, 8))
    print(sum_digits(2026))


# ============================================================
# Project 09 - The delivery price engine
# ============================================================
def project_09():
    FEES = {"A": 15, "B": 25, "C": 40}

    def delivery_fee(total, zone, **options):
        if zone not in FEES:
            raise ValueError(f"unknown zone {zone}")
        if total >= 300:
            return 0
        fee = FEES[zone]
        if options.get("express"):
            fee += 20
        return fee

    print(delivery_fee(150, "B"))
    print(delivery_fee(350, "C"))
    print(delivery_fee(100, "A", express=True))
    try:
        delivery_fee(100, "D")
    except ValueError as e:
        print("error:", e)


# ============================================================
# Project 10 - The national-ID toolkit
# ============================================================
def project_10():
    def is_valid(nid):
        return len(nid) == 14 and nid.isdigit() and nid[0] in "23"

    def birth_year(nid):
        century = 1900 if nid[0] == "2" else 2000
        return century + int(nid[1:3])

    def gender(nid):
        return "male" if int(nid[12]) % 2 == 1 else "female"

    def describe(nid):
        if not is_valid(nid):
            return "invalid ID"
        return f"born {birth_year(nid)}, {gender(nid)}"

    ids = ["29812251234571", "30105151234567", "123"]
    for line in map(describe, ids):
        print(line)


if __name__ == "__main__":
    choice = input("Project number (1-10): ").strip().zfill(2)
    globals()[f"project_{choice}"]()
