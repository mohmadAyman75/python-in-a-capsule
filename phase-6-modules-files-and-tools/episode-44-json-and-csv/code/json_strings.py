import json
order = {"customer": "Sara", "items": {"latte": 2}, "paid": True}
text = json.dumps(order)
print(text)
back = json.loads(text)
print(back["items"]["latte"])
