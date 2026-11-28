# ==================================================
#  Capsule Café  -  cafe.py
#  ONE file that grows. Every episode adds a few lines.
#
#  This is the file at the end of episode 09.
#  It starts from the file of episode 08.
#  Look for  # NEW 09  and  # CHANGED 09  to see what we added.
# ==================================================


# ---------- 1. The sign  (print: episodes 04 + 05) ----------
print("=" * 30)                          # CHANGED 09: a string times a number
print("   Welcome to Capsule Café")
print("=" * 30)                          # CHANGED 09
print("Open daily: 8 AM - 12 AM")
print()


# ---------- 2. The menu  (variables + types: episodes 06 + 07) ----------
tea_price = 20      # int
latte_price = 60    # int
cake_price = 85     # int
is_open = True      # bool
discount_percent = 10    # NEW 09: opening week, 10% off everything
star_price = 50          # NEW 09: every 50 EGP = 1 star

print("MENU")
print("Tea", tea_price, "EGP", sep="\t")
print("Latte", latte_price, "EGP", sep="\t")
print("Cake", cake_price, "EGP", sep="\t")
print("Open now:", is_open)
print("Opening week: " + str(discount_percent) + "% off everything!")   # NEW 09
print()


# ---------- 3. Hello  (input: episode 08) ----------
# input() always gives TEXT. A name is text -> no casting.
name = input("Your name: ")
print("Hi", name, "- what would you like?")


# ---------- 4. The order  (int: episode 08) ----------
# "How many" is a whole number -> int(), right away.
# Without int():  "2" * 20  ->  "22222222222222222222"
tea_count = int(input("How many tea? "))
latte_count = int(input("How many latte? "))
cake_count = int(input("How many cake? "))


# ---------- 5. The bill  (episode 08) ----------
tea_total = tea_count * tea_price
latte_total = latte_count * latte_price
cake_total = cake_count * cake_price
total = tea_total + latte_total + cake_total

discount = total * discount_percent / 100      # NEW 09: 10% of the total
to_pay = total - discount                      # NEW 09
stars = total // star_price                    # NEW 09: how many 50s fit?  ( // )
next_star = star_price - total % star_price    # NEW 09: what is left?      ( % )

print("Total:", total, "EGP")
print("To pay:", to_pay, "EGP")                # NEW 09


# ---------- 6. Pay  (float: episode 08) ----------
# Money can have decimals (like 100.5) -> float().
# Two steps this time, so you can see the text first:
paid_text = input("You pay: ")   # text:   "200"
paid = float(paid_text)          # number: 200.0
change = paid - to_pay           # CHANGED 09: to_pay, not total


# ---------- 7. The receipt  (str: episode 08) ----------
print()
print("-" * 30)                                # CHANGED 09
print("Order for " + name)
print("Tea x" + str(tea_count))       # str(): number -> text, so + works
print("Latte x" + str(latte_count))
print("Cake x" + str(cake_count))
print("-" * 30)                                # CHANGED 09
print("Total:", total, "EGP")          # commas: no str() needed
print("Discount:", discount, "EGP")            # NEW 09
print("To pay:", to_pay, "EGP")                # NEW 09
print("Paid:", paid, "EGP")
print("Change:", round(change, 2), "EGP")   # round(): 100.1 - 85 gives 15.0999... !
print("-" * 30)                                # CHANGED 09
print("Stars:", stars)                                       # NEW 09
print("Spend", next_star, "EGP more for 1 more star")        # NEW 09
print("-" * 30)                                              # NEW 09
print("Thank you,", name, end="! ")
print("See you soon :)")
