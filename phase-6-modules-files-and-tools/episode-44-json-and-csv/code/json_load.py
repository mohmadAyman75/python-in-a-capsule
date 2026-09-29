import json

with open("menu.json", encoding="utf-8") as f:
    menu = json.load(f)

print(type(menu))
print(menu["latte"] * 2)
print(menu["specials"][0])
