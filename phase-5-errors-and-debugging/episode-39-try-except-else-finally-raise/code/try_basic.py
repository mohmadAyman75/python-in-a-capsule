try:
    qty = int(input("Qty: "))
    print("You ordered", qty)
except ValueError:
    print("Please type a number")
print("still running!")
