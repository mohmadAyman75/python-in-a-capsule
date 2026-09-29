def price_with_tax(price, rate=14):
    """Return price after adding tax (rate in %)."""
    return round(price * (100 + rate) / 100, 2)

print(price_with_tax(60))
print(price_with_tax.__doc__)
