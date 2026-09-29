def line_total(price, qty):
    return price * qty

def bill(items):
    total = 0
    for price, qty in items:
        total += line_total(price, qty)
    return total

print(bill([(60, 2), (85, 1)]))
