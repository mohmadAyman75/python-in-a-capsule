def discount_for(amount):
    return 10 if amount >= 200 else 0


def parse_national_id(nid):
    if len(nid) != 14 or not nid.isdigit():
        raise ValueError("ID must be 14 digits")
    century = 1900 if nid[0] == "2" else 2000
    return century + int(nid[1:3])
