TAX = 14

def with_tax(price):
    return price * (100 + TAX) / 100

print(with_tax(100))
