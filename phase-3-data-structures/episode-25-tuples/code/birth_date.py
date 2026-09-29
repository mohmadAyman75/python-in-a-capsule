nid = "30105151234567"      # fake ID
birth = (2000 + int(nid[1:3]), int(nid[3:5]), int(nid[5:7]))
year, month, day = birth
print(birth)
print(f"{day:02}/{month:02}/{year}")
