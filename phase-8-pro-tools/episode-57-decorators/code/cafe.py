from functools import wraps

def log_order(func):
    @wraps(func)
    def wrapper(customer, *items):
        total = func(customer, *items)
        with open("orders.log", "a", encoding="utf-8") as f:
            f.write(f"{customer}: {items} = {total}\n")
        return total
    return wrapper

PRICES = {"latte": 60, "cookie": 30}

@log_order
def checkout(customer, *items):
    return sum(PRICES[i] for i in items)

print(checkout("Sara", "latte", "cookie"))
print(checkout("Omar", "latte"))
print(open("orders.log", encoding="utf-8").read())
