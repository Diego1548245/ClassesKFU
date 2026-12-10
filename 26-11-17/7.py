cluba = set(input().split())
clubb = set(input().split())

either = sorted(cluba | clubb)
both = sorted(cluba & clubb)
onlyA = sorted(cluba ^ clubb)
print(onlyA)