n = int(input(""))

for j in range(1, n+1):
    print(f"{j:3}", end="")

print()

for i in range (1, n+1):
    print(f"{i:3}", end="")
    for j in range(1, n+1):
        print(f"{(j * i):3}", end="")
    print()