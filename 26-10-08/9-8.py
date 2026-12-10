n = int(input("Number: "))

p = 0
for i in range(2, n + 1):
    d = True

    for j in range(2, i - 1):
        if i % j == 0:
            d = False
            break
    if d:
        p += 1
print(p)