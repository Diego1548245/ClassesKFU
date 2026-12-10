texto = "aaabccdddd"
char_actual = texto[0]
contador = 1
resultados = []

for i in range(1, len(texto)):
    if texto[i] == char_actual:
        contador += 1  
    else:
        resultados.append(f"{char_actual}{contador}")
        char_actual = texto[i]
        contador = 1
            
resultados.append(f"{char_actual}{contador}")
print(resultados)