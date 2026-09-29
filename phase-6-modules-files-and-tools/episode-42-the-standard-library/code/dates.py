from datetime import date, datetime, timedelta

exam = date(2026, 12, 20)
today = date(2026, 9, 24)
print("Days left:", (exam - today).days)

order_time = datetime(2026, 9, 24, 14, 35)
print(order_time.strftime("%d/%m/%Y %H:%M"))
print("Ready at:", (order_time + timedelta(minutes=10)).strftime("%H:%M"))
