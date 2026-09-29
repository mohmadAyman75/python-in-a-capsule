monday = ["Sara", "Omar", "Mona", "Sara"]
tuesday = ["Omar", "Ali", "Sara"]

mon, tue = set(monday), set(tuesday)
print("Customers Monday:", len(mon))
print("Came both days:", sorted(mon & tue))
print("New on Tuesday:", sorted(tue - mon))
print("All customers:", len(mon | tue))
