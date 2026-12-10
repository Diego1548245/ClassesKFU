letter = input("Word selected: ").lower()
s = input("Sentence: ").lower()
c = 0

for i in s:
    c += 1 if i == letter else c

print(c)