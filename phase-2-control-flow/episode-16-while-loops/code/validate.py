qty = input("Quantity: ")
while not qty.isdigit():
    print("Please type a number")
    qty = input("Quantity: ")
qty = int(qty)
print("You ordered", qty)
