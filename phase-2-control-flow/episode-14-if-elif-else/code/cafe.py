total = float(input("Order total: "))
is_member = input("Member? (yes/no): ").strip().lower() == "yes"

if total >= 200:
    discount = 10
elif is_member:
    discount = 5
else:
    discount = 0

final = total * (100 - discount) / 100
print(f"Discount: {discount}%")
print(f"To pay: {final:.2f} EGP")
