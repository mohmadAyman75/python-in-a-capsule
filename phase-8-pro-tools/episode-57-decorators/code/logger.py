def log(func):
    def wrapper(*args, **kwargs):
        print(f"→ {func.__name__}{args}")
        result = func(*args, **kwargs)
        print(f"← {result}")
        return result
    return wrapper

@log
def line_total(price, qty):
    return price * qty

line_total(60, 2)
