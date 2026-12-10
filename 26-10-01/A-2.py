n = int(input("Number: "))
i = 1

if n < 0:
    print("Unvalid input")

else:
    while n > 1:
        i *= n
        n -= 1
    print(i)