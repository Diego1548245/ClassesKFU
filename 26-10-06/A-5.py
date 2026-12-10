# #Filled
for i in range(5):
    for j in range(7):
        print("#", end="")
    print(end="\n")

print("\n")
#Borders
for i in range(5):
    for j in range(7):
        if i == 0 or i == 4 or j == 0 or j == 6:
            print("#", end="")
        else:
            print(" ", end="")
    print()