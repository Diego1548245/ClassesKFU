birthyear = int(input("Birthyear: "))

year = 2026 - birthyear
sec = year * 365 * 24 * 3600

print(f"{sec:,.0f}")
print(f"{sec:.1e}")