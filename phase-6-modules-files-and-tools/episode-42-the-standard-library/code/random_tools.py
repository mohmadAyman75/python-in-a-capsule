import random

menu = ["Latte", "Mocha", "Tea", "Cookie"]
print(random.randint(1, 6))          # a dice
print(random.choice(menu))           # a random item
print(random.sample(menu, 2))        # 2 different items
random.shuffle(menu)                 # mix the list in place
print(menu)
