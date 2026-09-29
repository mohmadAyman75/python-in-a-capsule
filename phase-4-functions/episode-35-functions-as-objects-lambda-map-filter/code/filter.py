prices = [45, 60, 85, 30, 120]
cheap = list(filter(lambda p: p < 60, prices))
print(cheap)

words = ["apple", "bat", "banana", "cat"]
print(list(filter(lambda w: len(w) > 3, words)))
