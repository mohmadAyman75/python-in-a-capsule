cart = []
prices = []
while True:
    item = input("Item (or 'done'): ").strip().title()
    if item == "Done":
        break
    price = float(input("  price: "))
    cart.append(item)
    prices.append(price)

print("\nYour cart:")
for i in range(len(cart)):
    print(f"  {cart[i]:<12}{prices[i]:>6.2f}")
print(f"  {'TOTAL':<12}{sum(prices):>6.2f}")
