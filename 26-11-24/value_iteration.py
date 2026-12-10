grades = {"Mía": 84, "Leo": 91}
print(list(grades.values()))

total = 0

for score in grades.values():
    total += score
print(total)