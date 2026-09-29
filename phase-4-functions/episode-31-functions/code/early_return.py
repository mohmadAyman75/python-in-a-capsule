def grade(score):
    if score >= 85:
        return "Excellent"
    if score >= 50:
        return "Pass"
    return "Fail"

for s in [90, 60, 30]:
    print(s, grade(s))
