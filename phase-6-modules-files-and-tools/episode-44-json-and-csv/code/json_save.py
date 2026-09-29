import json

menu = {"latte": 60, "mocha": 65, "specials": ["pumpkin latte"]}
with open("menu.json", "w", encoding="utf-8") as f:
    json.dump(menu, f, indent=2)

print(open("menu.json", encoding="utf-8").read())
