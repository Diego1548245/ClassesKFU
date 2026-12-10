n = int(input())

scores = {}

for i in range(n):
    name, score = input().split()
    scores[name] = int(score)

print(scores)
print(len(scores))