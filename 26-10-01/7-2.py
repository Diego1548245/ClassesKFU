n = int(input("Number: "))
suma = 0
i = 1

if n <= 0 :
    while i <= n :
        suma+=i
        i+=1

av = suma / n
print(suma)
print(f"{av:.2f}")