phone = "010 1234-5678"
digits = ""
for ch in phone:
    if not ch.isdigit():
        continue
    digits += ch
print(digits)
