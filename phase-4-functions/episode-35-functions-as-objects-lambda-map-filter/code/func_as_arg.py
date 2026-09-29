def apply(func, value):
    return func(value)

def double(x):
    return x * 2

print(apply(double, 21))
print(apply(len, "Capsule"))
print(apply(str.upper, "cafe"))
