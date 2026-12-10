n = int(input("Length: "))
a = [int(input()) for i in range(n)]
i, x, y = map(int, input().split())

b = a
c = a.copy()

b[i] = x
b.append(y)

print(a)
print(c)
print(a == b)