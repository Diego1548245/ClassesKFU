n = int(input("Whole positive number: "))
digit = 0
suma = 0
while n!= 0:
    digit += 1
    suma += (n % 10)
    n //= 10

print(digit)
print(suma)