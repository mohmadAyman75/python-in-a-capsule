class Menu:
    def __init__(self, items):
        self.items = items
    def __contains__(self, name):
        return name.lower() in self.items
    def __getitem__(self, name):
        return self.items[name.lower()]

menu = Menu({"latte": 60, "tea": 25})
print("Latte" in menu)
print(menu["TEA"])
