s1 = set(input().lower().split())
s2 = set(input().lower().split())
shared = sorted(s1 & s2)
union = s1 | s2
overlap = 100.0 if not union else (100 * len(shared) / len(union))
print(shared)
print(f"{overlap:.1f}%")