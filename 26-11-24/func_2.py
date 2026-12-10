word = "banana"
counts1 = {}
for ch in word:
    if ch not in counts1:
        counts1[ch] = 0
    counts1[ch] += 1
print("Func1:", counts1)

counts2 = {}
for ch in "abaac":
    counts2[ch] = counts2.get(ch, 0) + 1
print("Func2", counts2)

stock = {"pen": 5, "book": 0, "bag": 0}

for name in list(stock.keys()):
    if stock[name] == 0:
        del stock[name]
print("Func 3:", stock) 