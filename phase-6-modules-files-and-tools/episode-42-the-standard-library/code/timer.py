import time

start = time.perf_counter()
total = sum(range(1_000_000))
end = time.perf_counter()
print(f"took {end - start:.3f} seconds")
