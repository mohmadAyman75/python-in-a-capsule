import csv

sales = [("latte", 30, 60), ("mocha", 8, 65), ("cookie", 15, 30)]
with open("sales.csv", "w", newline="", encoding="utf-8") as f:
    writer = csv.writer(f)
    writer.writerow(["item", "qty", "price"])
    writer.writerows(sales)

print(open("sales.csv", encoding="utf-8").read())
