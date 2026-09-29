def parse_national_id(nid):
    if len(nid) != 14 or not nid.isdigit():
        raise ValueError("ID must be 14 digits")
    if nid[0] not in "23":
        raise ValueError("unknown century digit")
    return 1900 + (100 if nid[0] == "3" else 0) + int(nid[1:3])

for nid in ["30105151234567", "123", "90105151234567"]:
    try:
        print(parse_national_id(nid))
    except ValueError as e:
        print("invalid:", e)
