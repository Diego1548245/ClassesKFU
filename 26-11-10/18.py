n = int(input("Length: "))
a = [int(input()) for _ in range(n)]
x = int(input("Remove: "))

cleaned = []

for i in a:
    if i != x:
        cleaned.append(i)

print(cleaned)