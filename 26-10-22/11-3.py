a = input("First word: ")
b = input("Second word: ")

found = False
d = 0

if len(a) == len(b):
    for k in range(len(a)):
        if a[k:] + a[:k] == b:
            found = True
            d = k
            break

if found:
    print("Displacement:", d)
else:
    print("Not a rotation")