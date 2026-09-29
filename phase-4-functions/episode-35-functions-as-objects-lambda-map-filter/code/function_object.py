def shout(text):
    return text.upper() + "!"

say = shout            # no () → the function itself
print(say("hello"))
print(type(shout))
