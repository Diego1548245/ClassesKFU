n = int(input("Number: "))

for i in range(2, n + 1):
    if n % i == 0:
        print("Prime") if i == n else print("Not prime")
        print("Divisor:",i)
        break
