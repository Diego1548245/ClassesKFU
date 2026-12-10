words = input().split()

counts = {}
for word in words:
    if word in counts:
        counts[word] += 1
    else:
        counts[word] = 1

most_frequent_word = ""
max_count = 0

for word in words:
    if counts[word] > max_count:
        max_count = counts[word]
        most_frequent_word = word

print(most_frequent_word)
print(max_count)