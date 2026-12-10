s1 = input()
s2 = input()

min_len = min(len(s1), len(s2))
prefix = ""

for i in range(min_len):
    if s1[i] == s2[i]:
        prefix += s1[i]
    else:
        break

print(prefix)