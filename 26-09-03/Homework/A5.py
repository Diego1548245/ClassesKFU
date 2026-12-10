a = int(input("First number: "))
b = int(input("Second number: "))
c = int(input("First number: "))

a, b, c = b, c, a

print(f"New set: {a, b, c}")