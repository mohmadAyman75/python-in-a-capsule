nid = "30105151234567"   # fake ID
year = nid[1:3]
month = nid[3:5]
day = nid[5:7]
print("Born:", day + "/" + month + "/20" + year)
age = 2026 - (2000 + int(year))
print("Age:", age)
