import random

aciertos = 0
total_rondas = 10

print("Exam...")

for ronda in range(1, total_rondas + 1):
    num1 = random.randint(1, 10)
    num2 = random.randint(1, 10)
    resultado_real = num1 * num2
    
    print(f"\nRonda {ronda}: ¿Cuánto es {num1} × {num2}?")
    
    respuesta = int(input("Tu respuesta: "))
    if respuesta == resultado_real:
        print("Correct")
        aciertos += 1
    else:
        print(f"Incorrect. Answer: {resultado_real}.")

print(f"Puntaje final: {aciertos} de {total_rondas} correctas.")
print("Barra de estrellas: " + "★" * aciertos)
