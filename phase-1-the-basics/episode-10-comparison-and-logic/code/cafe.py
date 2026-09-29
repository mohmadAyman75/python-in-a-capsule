total = float(input("Order total: "))
is_member = input("Member? (yes/no): ") == "yes"

gets_discount = total >= 200 or is_member
free_delivery = total >= 300 and is_member

print("Discount:", gets_discount)
print("Free delivery:", free_delivery)
