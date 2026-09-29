def discount_for(amount):
    return 10 if amount >= 200 else 0

assert discount_for(250) == 10
assert discount_for(50) == 0
assert discount_for(200) == 10
print("all good!")
assert discount_for(199) == 10, "199 should get no discount"
