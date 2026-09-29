menu = ["Espresso", "Latte", "Mocha", "Cheesecake"]
prices = [45, 60, 65, 85]

print("== Capsule Café menu ==")
for i in range(len(menu)):
    print(f"{i + 1}) {menu[i]:<12}{prices[i]:>4} EGP")

choice = int(input("Choose: ")) - 1
print(f"You chose {menu[choice]} — {prices[choice]} EGP")
