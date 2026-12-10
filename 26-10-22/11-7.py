nombre = input("Full name: ")
email = input("Email: ")

partes = nombre.strip().lower().split()
login = partes[0][0] + "." + partes[-1]

una_arroba = email.count("@") == 1
posicion = email.find("@")
algo_antes = posicion > 0
punto_despues = "." in email[posicion + 1:]
sin_punto_final = not email.endswith(".")
sin_espacios = " " not in email

valido = una_arroba and algo_antes and punto_despues and sin_punto_final and sin_espacios

print("Login:", login)
print("Email valid:", valido)

if valido:
    print("Domain:", email[posicion + 1:])