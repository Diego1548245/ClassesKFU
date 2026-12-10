a = int(input("Enter side a: "))
b = int(input("Enter side b: "))
c = int(input("Enter side c: "))

if a < b + c and b < a + c and c < a + b:
    print("Triangle")
else:
    print("Not a triangle")