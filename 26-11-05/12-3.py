n = [1, 1, 3, 4, 5]
k = int(input("Rotate by: "))

k = k % len(n)
rotated = n[k:] + n[:k]

print(rotated)
print("Original:", n)