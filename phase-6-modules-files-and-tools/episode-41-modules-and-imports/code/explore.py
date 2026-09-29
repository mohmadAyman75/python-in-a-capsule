import math
print([n for n in dir(math) if not n.startswith("_")][:8])
help(math.ceil)
