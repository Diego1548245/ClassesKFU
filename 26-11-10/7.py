a = int(input("Lenght of list: "))
n = [int(input()) for i in range(a)]

new = []

for i in n:
    if i not in new:
        new.append(i)
print(new)