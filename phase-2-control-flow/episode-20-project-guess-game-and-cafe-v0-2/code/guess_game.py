import random

secret = random.randint(1, 20)
tries = 0
while True:
    guess = input("Guess (1-20): ")
    if not guess.isdigit():
        print("  numbers only!")
        continue
    guess = int(guess)
    tries += 1
    if guess < secret:
        print("  higher ↑")
    elif guess > secret:
        print("  lower ↓")
    else:
        print(f"Correct! {tries} tries")
        break
