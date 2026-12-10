letters = ["a", "b", "c", "d", "b"]
unique = []

include = unique.append

for letter in letters:
    if letter not in unique:
        include(letter)
        
print(unique)
print(letters)