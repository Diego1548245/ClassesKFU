s = input("Sentence: ")
vow = 0
con = 0
dig = 0
spa = 0

for i in s:
    if i.isalpha():
        if i in "aeiou" : vow += 1
        else : con += 1
    elif i.isdigit():
        dig += 1
    elif i == " ":
        spa += 1

print(f"Vowels: {vow}")
print(f"Consonants: {con}")
print(f"Digits: {dig}")
print(f"Spaces: {spa}")