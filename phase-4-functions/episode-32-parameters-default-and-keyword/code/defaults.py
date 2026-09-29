def make_drink(name, size="M", sugar=1):
    return f"{name} ({size}), sugar: {sugar}"

print(make_drink("Latte"))
print(make_drink("Latte", "L"))
print(make_drink("Tea", sugar=0))
