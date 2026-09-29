def greet(name):
    def message():
        return f"Welcome, {name}!"
    return message()

print(greet("Sara"))
