orders = "45 60 150 85 30"
for price in orders.split():
    if int(price) > 100:
        print("Big order found:", price)
        break
    print("checked", price)
