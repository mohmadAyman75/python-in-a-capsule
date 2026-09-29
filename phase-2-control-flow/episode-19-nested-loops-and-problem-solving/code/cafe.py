drinks = "Espresso:45 Latte:60 Mocha:65"

print(f"{'':<10}{'S':>5}{'M':>5}{'L':>5}")
for pair in drinks.split():
    name = pair.split(":")[0]
    price = int(pair.split(":")[1])
    print(f"{name:<10}", end="")
    for extra in range(0, 30, 10):
        print(f"{price + extra:>5}", end="")
    print()
