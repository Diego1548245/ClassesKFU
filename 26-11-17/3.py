n = int(input())
students = []

for _ in range(n):
    name, score = input().split()
    students.append((name, int(score)))

for name, score in students:
    if score >= 60:
        print("Passed:",name)