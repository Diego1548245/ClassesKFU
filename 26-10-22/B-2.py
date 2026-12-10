texto = input("Text: ")
sub = input("Subchain: ")

total = 0
pos = texto.find(sub)
while pos != -1:
    print("Posicion:", pos)
    total += 1
    pos = texto.find(sub, pos + 1)

print("Total:", total)