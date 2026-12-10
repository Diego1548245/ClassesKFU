w = input("Word: ")

n = len(w)

if n // 2 == 1:
    middle = w[n // 2]

else:
    middle = w[(n // 2 - 1):(n // 2 + 1)]

print(middle)
print(w[:n // 2], "|", w[n // 2:])