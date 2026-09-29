drinks = "Latte Mocha Tea".split()
sizes = "S M L".split()
count = 0
for drink in drinks:
    for size in sizes:
        count += 1
        print(f"{drink}-{size}", end="  ")
    print()
print("Options:", count)
