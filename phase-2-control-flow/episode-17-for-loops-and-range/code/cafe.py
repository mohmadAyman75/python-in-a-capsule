stamps = int(input("Stamps collected: "))
print("Loyalty card:")
for i in range(1, 11):
    if i <= stamps:
        print("[x]", end=" ")
    else:
        print("[ ]", end=" ")
print()
print(f"{10 - stamps} more for a FREE drink!")
