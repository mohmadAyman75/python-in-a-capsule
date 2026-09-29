def log_order(text):
    with open("orders.log", "a", encoding="utf-8") as f:
        f.write(text + "\n")

log_order("14:35 Latte x2")
log_order("14:40 Tea x1")
print(open("orders.log", encoding="utf-8").read())
