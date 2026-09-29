def ask_int(prompt, low, high):
    while True:
        try:
            value = int(input(prompt))
        except ValueError:
            print("  numbers only")
            continue
        if low <= value <= high:
            return value
        print(f"  between {low} and {high}, please")

qty = ask_int("Qty (1-10): ", 1, 10)
print("OK:", qty)
