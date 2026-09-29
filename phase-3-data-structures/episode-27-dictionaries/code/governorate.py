GOV = {"01": "Cairo", "02": "Alexandria", "21": "Giza",
       "12": "Dakahlia", "88": "Born abroad"}

nid = input("National ID: ")          # fake: 30105151201234
code = nid[7:9]
print("Governorate:", GOV.get(code, "unknown"))
