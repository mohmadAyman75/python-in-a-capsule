names = ["  sara ", "OMAR", "mona"]
clean = [n.strip().title() for n in names]
print(clean)

words = "latte mocha tea".split()
lengths = [len(w) for w in words]
print(lengths)
