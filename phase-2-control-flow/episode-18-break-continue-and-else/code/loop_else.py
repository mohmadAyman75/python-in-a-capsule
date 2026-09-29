menu = "latte mocha tea espresso"
wanted = input("Drink: ").strip().lower()
for item in menu.split():
    if item == wanted:
        print("Yes, we have it!")
        break
else:
    print("Sorry, not on the menu")
