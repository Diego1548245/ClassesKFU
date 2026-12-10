grades = {"Mía": 84, "Leo": 91}
print(list(grades.keys()))
for name in grades.keys():
    print(name)

for name in grades:
    print(name, grades[name])