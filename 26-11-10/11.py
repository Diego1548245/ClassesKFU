n = int(input("Length: "))
a = [int(input()) for i in range(n)]

no_neg = [n if n > 0 else 0 for n in a]

no_dup = []
include = no_dup.append

for i in no_neg:
    if i not in no_dup:
        include(i)
sort_no_dup = sorted(no_dup)

print(no_neg)
print(no_dup)
print(sort_no_dup)
print(a)