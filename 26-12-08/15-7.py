def with_bonus(scores, bonus):
    return [min(score + bonus, 100) for score in scores]

original = [80, 98]
updated = with_bonus(original, 5)
print(updated)
print(original)