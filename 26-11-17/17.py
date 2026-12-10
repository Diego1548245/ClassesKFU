n = int(input())
routes = set()
duplicates = 0
for _ in range(n):
    a, b = input().split()
    route = (a, b) if a <= b else (b, a)
    if route in routes:
        duplicates += 1
    else:
        routes.add(route)
print(sorted(routes))
print(duplicates)