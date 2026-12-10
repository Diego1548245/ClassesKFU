sub = input()
words = input().split()

count = 0
for word in words:
    if sub in word:
        count += 1

print(count)