s = "Python"

print(s[0], s[5], s[-1], s[-6])
print(len(s))

print("th" in s, "x" in s)
print(s + "3", "-" * 5)
for i in range(len(s)):
    print(i, s[i], end=" ")
print()
print(s[1:4], s[:2], s[3:], s[:])
print(s[::2], s[::-1], s[1:5:2])

first_half = s[:len(s) // 2]
without_first = s[1:]
last_three = s[-3:]
print(first_half, without_first, last_three)