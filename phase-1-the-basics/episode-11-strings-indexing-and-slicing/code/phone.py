phone = "01012345678"
prefix = phone[:3]
print("Network code:", prefix)

hidden = phone[:3] + "*" * 5 + phone[-3:]
print("Hidden:", hidden)
