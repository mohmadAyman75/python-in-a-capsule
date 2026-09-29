import csv

total = 0
with open("sales.csv", encoding="utf-8") as f:
    for row in csv.DictReader(f):
        income = int(row["qty"]) * int(row["price"])
        total += income
        print(f"{row['item']:<8}{income:>6}")
print("TOTAL", total)
