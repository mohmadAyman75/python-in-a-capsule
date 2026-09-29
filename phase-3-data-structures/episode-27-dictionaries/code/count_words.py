orders = "latte tea latte mocha latte tea".split()
count = {}
for o in orders:
    count[o] = count.get(o, 0) + 1
print(count)
