while True:
    pw = input("New password: ")
    if len(pw) < 8:
        print("  too short")
        continue
    has_digit = False
    for ch in pw:
        if ch.isdigit():
            has_digit = True
            break
    if not has_digit:
        print("  add a number")
        continue
    print("Password saved!")
    break
