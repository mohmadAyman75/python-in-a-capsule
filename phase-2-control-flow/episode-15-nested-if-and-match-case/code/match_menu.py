choice = input("Choose 1-3: ")

match choice:
    case "1":
        print("Espresso - 45 EGP")
    case "2":
        print("Latte - 60 EGP")
    case "3":
        print("Cheesecake - 85 EGP")
    case _:
        print("Not on the menu")
