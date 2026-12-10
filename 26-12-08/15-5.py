def average(scores):
    if not scores:
        return None
    return sum(scores) / len(scores)

print(average([80, 100]))
print(average([]))