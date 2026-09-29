prices = [45, 60, 85]
with_tax = list(map(lambda p: round(p * 1.14, 2), prices))
print(with_tax)

words = ["hello", "world"]
print(list(map(str.upper, words)))
