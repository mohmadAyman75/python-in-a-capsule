MENU = (
    ("Espresso", 45),
    ("Latte", 60),
    ("Mocha", 65),
    ("Cheesecake", 85),
)
for n, (name, price) in enumerate(MENU, start=1):
    print(f"{n}) {name:<11}{price:>4} EGP")
choice = int(input("Choose: "))
name, price = MENU[choice - 1]
print(f"→ {name}: {price} EGP")
