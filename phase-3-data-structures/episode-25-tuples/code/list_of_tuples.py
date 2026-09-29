menu = [("Espresso", 45), ("Latte", 60), ("Cheesecake", 85)]
for name, price in menu:
    print(f"{name:<11}{price:>4}")
print("items:", len(menu))
