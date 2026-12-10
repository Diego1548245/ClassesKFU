alfabeto = "abcdefghijklmnopqrstuvwxyz"

palabra = input("Word: ")
k = int(input("K displacement: "))

resultado = ""
for ch in palabra:
    i = alfabeto.find(ch)
    if i != -1:
        resultado += alfabeto[(i + k) % 26]
    else:
        resultado += ch

print(resultado)