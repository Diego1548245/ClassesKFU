original = input().split()
seen = set()
unique = []
for name in original:
    if name not in seen:
        seen.add(name)
        unique.append(name)
print(unique)
print(original)