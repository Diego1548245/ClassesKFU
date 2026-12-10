a = int(input())
s = [float(input()) for n in range(a)]

s.sort()

print("Lowest number:", s[0])
print("Higher number:", s[-1])
print("Sum of numbers:", sum(s))