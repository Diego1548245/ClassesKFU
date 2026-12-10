names = input().split()
unique_names = sorted(set(names))

visits = len(names)
distinct = len(unique_names)
extra = visits - distinct

print(visits)
print(distinct)
print(extra)
print(unique_names)