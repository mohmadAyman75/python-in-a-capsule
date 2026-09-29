names = ["Sara", "Omar", "Mona"]
scores = [78, 91, 85]
pairs = sorted(zip(scores, names), reverse=True)
for rank, (score, name) in enumerate(pairs, start=1):
    print(f"#{rank} {name:<5} {score}")
