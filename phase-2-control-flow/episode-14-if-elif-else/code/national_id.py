nid = input("National ID: ")    # fake: 29812251234567

if nid[0] == "2":
    century = 1900
elif nid[0] == "3":
    century = 2000
else:
    century = None

year = century + int(nid[1:3])
if int(nid[12]) % 2 == 1:
    gender = "male"
else:
    gender = "female"
print(f"Born in {year}, {gender}")
