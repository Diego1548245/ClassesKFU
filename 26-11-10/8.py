n = int(input("Length: "))
k = int(input("Rotate by: "))
s = [int(input()) for i in range(n)]

k = k % n
rotated = s[k:] + s[:k]

print("Rotated:", rotated)
print("Original:", s)