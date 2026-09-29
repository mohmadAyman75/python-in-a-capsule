menu = [("Latte", 60), ("Tea", 25), ("Cheesecake", 85)]
print(sorted(menu, key=lambda item: item[1]))

students = [{"name": "Sara", "grade": 91}, {"name": "Omar", "grade": 78}]
best = max(students, key=lambda s: s["grade"])
print(best["name"])
