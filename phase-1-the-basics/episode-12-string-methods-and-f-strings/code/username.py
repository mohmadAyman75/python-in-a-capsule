email = input("Email: ").strip().lower()
at = email.find("@")
username = email[:at]
domain = email[at + 1:]
print(f"Hi {username.title()}! ({domain})")
