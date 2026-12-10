w = input("Word in lowercase: ")
s = int(input("Shift: "))
f = ""

for i in w:
    if i.isalpha():
        n = (ord(i) - 97 + s )% 26
        m = chr(n + 97)
        f += m
    else:
        f += i
print(f)