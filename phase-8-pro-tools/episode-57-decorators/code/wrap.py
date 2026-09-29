def shout(func):
    def wrapper():
        return func().upper() + "!"
    return wrapper

def greet():
    return "welcome to capsule café"

greet = shout(greet)
print(greet())
