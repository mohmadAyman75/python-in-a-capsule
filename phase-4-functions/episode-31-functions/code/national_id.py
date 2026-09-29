def parse_national_id(nid):
    """Return (birth_year, gender) from a fake Egyptian ID."""
    century = 1900 if nid[0] == "2" else 2000
    year = century + int(nid[1:3])
    gender = "male" if int(nid[12]) % 2 == 1 else "female"
    return year, gender

year, gender = parse_national_id("29812251234567")
print(year, gender)
