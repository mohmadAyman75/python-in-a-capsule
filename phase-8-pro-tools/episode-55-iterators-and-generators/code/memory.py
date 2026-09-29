import sys
big_list = [i for i in range(1_000_000)]
big_gen = (i for i in range(1_000_000))
print(sys.getsizeof(big_list), "bytes")
print(sys.getsizeof(big_gen), "bytes")
print(sum(big_gen))
