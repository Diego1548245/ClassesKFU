n = int(input("Number: "))

d = 0

for i in range(2, n):
    if n % i == 0:
        d = i
        break
if d == 0:
    print(n, "is prime")
else:
    print(n, "is not prime. Smallest divisor:", d)