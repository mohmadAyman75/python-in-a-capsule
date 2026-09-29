class Account:
    def __init__(self, balance=0):
        self._balance = balance            # _ = "internal, please don't touch"

    def deposit(self, amount):
        if amount <= 0:
            raise ValueError("deposit must be positive")
        self._balance += amount

    def withdraw(self, amount):
        if amount > self._balance:
            raise ValueError("not enough money")
        self._balance -= amount

    def balance(self):
        return self._balance

acc = Account(100)
acc.deposit(50)
try:
    acc.withdraw(500)
except ValueError as e:
    print("refused:", e)
print(acc.balance())
