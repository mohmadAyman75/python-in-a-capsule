def orders(path):
    with open(path, encoding="utf-8") as f:
        for line in f:
            time, item = line.split()
            yield time, item

lattes = sum(1 for _, item in orders("orders.log") if item == "latte")
print("lattes sold:", lattes)
