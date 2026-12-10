n = int(input())
records = []
for _ in range(n):
    name, score = input().split()
    records.append((name, int(score)))
max_score = max(score for _, score in records)
print(max_score)
for name, score in records:
    if score == max_score:
        print(name)