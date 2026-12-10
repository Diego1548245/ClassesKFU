n = int(input("Length: "))
numbers = [int(input(f"Number {l+1}: ")) for l in range(n)]

neg = []
zero = []
pos = []

for i in numbers:
    if i < 0:
        neg.append(i)

    elif i == 0:
        zero.append(i)

    elif i > 0:
        pos.append(i)

result = neg + zero + pos
print(result)