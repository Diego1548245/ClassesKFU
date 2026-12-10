grades = {"Mía": 84, "Leo": 91}
print(list(grades.items()))

for name, score in grades.items():
    print(f"{name}: {score}")