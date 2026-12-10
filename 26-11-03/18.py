s = input()
k = int(input())
inicio = s[:k]

if k > 0:
    fin = s[-k:]
else:
    fin = ""

longitud_medio = len(s) - (2 * k)

medio = "*" * longitud_medio

resultado = inicio + medio + fin
print(resultado)
