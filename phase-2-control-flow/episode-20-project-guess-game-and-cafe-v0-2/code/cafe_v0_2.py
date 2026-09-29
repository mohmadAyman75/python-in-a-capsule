import random

total = 0
bonus = 0          # extra discount from the game (%)

while True:
    print("\n== Capsule Café ==")
    print("1) Order  2) Bill  3) Play & win  0) Exit")
    choice = input("> ").strip()

    match choice:
        case "1":
            print("a) Espresso 45  b) Latte 60  c) Cheesecake 85")
            item = input("Item: ").strip().lower()
            match item:
                case "a": name, price = "Espresso", 45
                case "b": name, price = "Latte", 60
                case "c": name, price = "Cheesecake", 85
                case _:
                    print("Unknown item")
                    continue
            qty = input("Qty: ")
            while not qty.isdigit():
                qty = input("Qty (number): ")
            total += price * int(qty)
            print(f"+ {qty} x {name}  → total {total} EGP")

        case "2":
            discount = 10 if total >= 200 else 0
            discount += bonus
            final = total * (100 - discount) / 100
            print(f"Total {total} EGP, discount {discount}% → pay {final:.2f} EGP")

        case "3":
            if bonus:
                print("You already won today :)")
                continue
            secret = random.randint(1, 5)
            for attempt in range(2):
                if input("Guess 1-5: ") == str(secret):
                    print("You win 10% off!")
                    bonus = 10
                    break
            else:
                print(f"No luck — it was {secret}")

        case "0":
            print("Bye!")
            break
        case _:
            print("Choose 0-3")
