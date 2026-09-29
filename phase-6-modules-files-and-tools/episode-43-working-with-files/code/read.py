with open("orders.txt", encoding="utf-8") as f:
    content = f.read()
print(content)

with open("orders.txt", encoding="utf-8") as f:
    for line in f:
        print("->", line.strip())
