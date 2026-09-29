import time
from functools import wraps

def timer(func):
    @wraps(func)                     # keep the original name/docstring
    def wrapper(*args, **kwargs):
        start = time.perf_counter()
        result = func(*args, **kwargs)
        ms = (time.perf_counter() - start) * 1000
        print(f"{func.__name__} took {ms:.1f} ms")
        return result
    return wrapper

@timer
def daily_report(n):
    return sum(i * 60 for i in range(n))

daily_report(200_000)
