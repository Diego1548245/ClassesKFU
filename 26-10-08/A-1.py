for i in range(6):
    print(f"{i:3}", end="")

print()

for i in range(1, 6):
    print(f"{i:3}", end="")
    for j in range(1, 6):
        print(f"{i+j:3}", end="")
    print()