grades = []
for i in range(3):
    g = int(input(f"Grade {i + 1}: "))
    grades = grades + [g]
print(grades)
print("Best:", max(grades))
