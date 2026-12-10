n = int(input())
seen = set()
repeated = set()
extra = 0
for _ in range(n):
    seat = tuple(input().split())
    if seat in seen:
        repeated.add(seat)
        extra += 1
    else:
        seen.add(seat)
print(len(seen))
print(sorted(repeated))
print(extra)