temperature = [18, 22, 20, 17, 25]

print(temperature[0])

print(temperature[-1])
suma = 0
count = 0

for i in temperature:
    if i > 20:
        count += 1
    suma += i
average = suma / len(temperature)

print(count)
print(f"{average:.1f}")