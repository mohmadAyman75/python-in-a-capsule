def make_profile(name, **info):
    print("Name:", name)
    for key, value in info.items():
        print(f"  {key}: {value}")

make_profile("Sara", city="Tanta", drink="Latte", member=True)
