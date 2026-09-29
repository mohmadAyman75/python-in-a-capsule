menu = {
    "Drinks": {"Hot": ["Latte", "Tea"], "Cold": ["Iced Mocha"]},
    "Desserts": ["Cheesecake", "Cookie"],
}

def show(data, indent=0):
    if isinstance(data, dict):
        for key, value in data.items():
            print("  " * indent + key + ":")
            show(value, indent + 1)
    else:
        for item in data:
            print("  " * indent + "- " + item)

show(menu)
