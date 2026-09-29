prices = [60, 45, 85]
average = sum(prices) / len(prices) - 1   # bug: should not subtract
print(round(average, 2))
expected = (60 + 45 + 85) / 3
print(average == expected)
