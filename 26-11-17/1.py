x, y = int(input()), int(input())

t = (x, y)

rev_t = (t[::-1])

print(f"Point: {t}")
print(f"First: {t[0]}")
print(f"Last: {t[-1]}")
print(f"Reversed: {rev_t}")