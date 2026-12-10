import os
os.system("cls")

n = int(input("Number: "))

positive = n > 0

two_digit = (10 <= n <= 99) or (-99 <= n <= -10)

print(f"Even: {n % 2 == 0}")
print(f"Positive: {positive}")
print(f"Exactly two digits: {two_digit}")

#3 blocks y todo lo demas