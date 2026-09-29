import random
from datetime import datetime

MENU = {"latte": 60, "mocha": 65, "cookie": 30}
customers = ["Sara", "Omar", "Mona", "Ali"]

now = datetime(2026, 9, 24, 17, 5)          # use datetime.now() for real
print("Order time:", now.strftime("%d/%m/%Y %H:%M"))

happy_hour = 16 <= now.hour < 18
lucky = random.choice(customers)
print("Happy hour!" if happy_hour else "Regular prices")
print(f"Today's lucky customer: {lucky} (free cookie)")
