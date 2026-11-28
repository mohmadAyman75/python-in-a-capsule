# ==================================================
#  Capsule Café  -  cafe.py
#  ONE file that grows. Every episode adds a few lines.
#
#  This is the file at the end of episode 11.
#  It starts from the file of episode 10.
#  Look for  # NEW 11  to see what we added.
# ==================================================


# ---------- 1. The sign  (print: episodes 04 + 05) ----------
print("=" * 30)
print("   Welcome to Capsule Café")
print("=" * 30)
print("Open daily: 8 AM - 12 AM")
print()


# ---------- 2. The menu  (variables + types: episodes 06 + 07) ----------
tea_price = 20      # int
latte_price = 60    # int
cake_price = 85     # int
is_open = True      # bool
discount_percent = 10    # opening week, 10% off everything
star_price = 50          # every 50 EGP = 1 star

print("MENU")
print("Tea", tea_price, "EGP", sep="\t")
print("Latte", latte_price, "EGP", sep="\t")
print("Cake", cake_price, "EGP", sep="\t")
print("Open now:", is_open)
print("Opening week: " + str(discount_percent) + "% off everything!")
print()


# ---------- 3. Hello  (input: episode 08) ----------
# input() always gives TEXT. A name is text -> no casting.
name = input("Your name: ")
print("Hi", name, "- what would you like?")
has_card = input("Do you have a Capsule card? (yes/no): ") == "yes"   # True or False

phone = input("Phone number: ")                    # NEW 11: like 01012345678
phone_ok = len(phone) == 11                        # NEW 11: Egyptian numbers have 11 digits
print("Phone OK:", phone_ok)                       # NEW 11
order_number = phone[-3:]                          # NEW 11: the last 3 digits
hidden_phone = phone[:3] + "*" * 5 + phone[-3:]    # NEW 11: hide the middle
cup_letter = name[0]                               # NEW 11: the first letter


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

discount = total * discount_percent / 100      # 10% of the total
to_pay = total - discount
stars = total // star_price                    # how many 50s fit?  ( // )
next_star = star_price - total % star_price    # what is left?      ( % )

free_cookie = total >= 200 or has_card         # one of them is enough
vip = has_card and stars >= 5                  # we need both

print("Total:", total, "EGP")
print("To pay:", to_pay, "EGP")


# ---------- 6. Pay  (float: episode 08) ----------
# Money can have decimals (like 100.5) -> float().
# Two steps this time, so you can see the text first:
paid_text = input("You pay: ")   # text:   "200"
paid = float(paid_text)          # number: 200.0
change = paid - to_pay
enough_money = paid >= to_pay


# ---------- 7. The receipt  (str: episode 08) ----------
print()
print("-" * 30)
print("Order #" + order_number)                   # NEW 11
print("Order for " + name)
print("Phone: " + hidden_phone)                   # NEW 11
print("On your cup: " + cup_letter)               # NEW 11
print("Tea x" + str(tea_count))       # str(): number -> text, so + works
print("Latte x" + str(latte_count))
print("Cake x" + str(cake_count))
print("-" * 30)
print("Total:", total, "EGP")          # commas: no str() needed
print("Discount:", discount, "EGP")
print("To pay:", to_pay, "EGP")
print("Paid:", paid, "EGP")
print("Enough money:", enough_money)
print("Change:", round(change, 2), "EGP")   # round(): 100.1 - 85 gives 15.0999... !
print("-" * 30)
print("Stars:", stars)
print("Spend", next_star, "EGP more for 1 more star")
print("Free cookie:", free_cookie)
print("VIP:", vip)
print("-" * 30)
print("Thank you,", name, end="! ")
print("See you soon :)")
