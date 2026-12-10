frase = input("Frase: ")
palabras = frase.split()

contador = 0
for w in palabras:
    if w[0].lower() in "aeiou":
        contador += 1

invertida = " ".join(palabras[::-1])

print("Vowel starting words:", contador)
print(invertida)