def make_discount(percent):
    def apply(price):
        return price * (100 - percent) / 100
    return apply                  # the function itself, no ()

student = make_discount(20)
member = make_discount(10)
print(student(60), member(60))
