pw = input("Password: ")
up = False
dig = False
sym = False
for ch in pw:
    if ch.isupper(): up = True
    if ch.isdigit(): dig = True
    if not ch.isalpha(): sym = True

if up and dig and sym and len(pw) >= 8: print("Strong")

elif (up and dig) or (up and sym) or (dig and sym): print("Medium")

else: print("Weak")