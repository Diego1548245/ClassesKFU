fecha = input("Fecha (dd.mm.yyyy): ")

partes = fecha.split(".")
nueva = partes[2] + "-" + partes[1] + "-" + partes[0]

print(nueva)