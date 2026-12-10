frase = input("Text: ")
palabras = frase.split()

mas_larga = ""
for w in palabras:
    if len(w) > len(mas_larga):
        mas_larga = w

unidas = "-".join(palabras)

capitalizadas = ""
for w in palabras:
    capitalizadas += w[0].upper() + w[1:] + " "
capitalizadas = capitalizadas.strip()

print("Longest:", mas_larga, len(mas_larga))
print("Joined:", unidas)
print("Capitalised:", capitalizadas)