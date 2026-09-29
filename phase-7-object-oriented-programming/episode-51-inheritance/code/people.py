class Person:
    def __init__(self, name, age):
        self.name, self.age = name, age
    def intro(self):
        return f"I'm {self.name}, {self.age}"

class Student(Person):
    def __init__(self, name, age, university):
        super().__init__(name, age)
        self.university = university
    def intro(self):
        return super().intro() + f", studying at {self.university}"

class Barista(Person):
    def intro(self):
        return super().intro() + ", I make great lattes"

for p in [Student("Sara", 20, "Tanta Uni"), Barista("Omar", 25)]:
    print(p.intro())
