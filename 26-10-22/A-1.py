palabra = input("Palabra: ")

extremos = palabra[0] + palabra[-1]
medio = palabra[1:-1]
es_palindromo = palabra == palabra[::-1]

print("Extremos:", extremos)
print("Sin extremos:", medio)
print("Palíndromo:", es_palindromo)