s = input("").split(",")
t = []

for item in s:
    print(item)
    clean = item.strip()
    print(clean)
    t.append(clean)

print(len(t))
print(" | ".join(t))