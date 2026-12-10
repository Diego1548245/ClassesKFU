a = int(input("First number: "))
b = int(input("Second number: "))

# First b ** 2 Second (b**2) / a Third ((b**2)/a) - b Final (((b**2)/a) - b) + a

x = (a + b) ** 2 / (a - b)
y = a + b ** 2 / a - b

print(f"First result: {x:.3f}")
print(f"Second result: {y:.3f}")