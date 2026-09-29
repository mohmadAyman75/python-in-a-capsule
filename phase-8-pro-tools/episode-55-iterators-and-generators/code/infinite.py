def order_numbers(start=1):
    n = start
    while True:
        yield f"#{n:04}"
        n += 1

numbers = order_numbers()
for _ in range(3):
    print(next(numbers))
