zone = input("Zone (A/B/C): ").strip().upper()
total = float(input("Order total: "))

match zone:
    case "A": fee = 15
    case "B": fee = 25
    case "C": fee = 40
    case _: fee = None

if fee is None:
    print("We don't deliver there yet")
elif total >= 300:
    print("Free delivery!")
else:
    print(f"Delivery fee: {fee} EGP")
