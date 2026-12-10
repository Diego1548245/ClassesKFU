n = int(input("Number: "))
s = 1
for i in range (2, n + 1):
    s += i ** 2

print("Sum of squares:", s)
print("Equivalent") if s == (n * (n+1) * ((2 * n) + 1)) / 6 else print("Not equivalent")