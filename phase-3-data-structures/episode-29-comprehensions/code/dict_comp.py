squares = {x: x ** 2 for x in range(5)}
print(squares)

menu = {"latte": 60, "mocha": 65, "tea": 25}
with_tax = {k: round(v * 1.14, 2) for k, v in menu.items()}
print(with_tax)
