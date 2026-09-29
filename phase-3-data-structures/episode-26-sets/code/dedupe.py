emails = ["a@x.com", "b@x.com", "a@x.com"]
clean = list(set(emails))
print(len(emails), "→", len(clean))

seen = set()
ordered = []
for e in emails:
    if e not in seen:
        seen.add(e)
        ordered.append(e)
print(ordered)
