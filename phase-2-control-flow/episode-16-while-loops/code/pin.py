PIN = "2468"
tries = 0
entered = input("PIN: ")
while entered != PIN and tries < 2:
    tries += 1
    print("Wrong PIN")
    entered = input("PIN: ")

if entered == PIN:
    print("Welcome!")
else:
    print("Card blocked")
