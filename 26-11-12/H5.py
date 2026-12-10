text_one = "python makes code clear"
text_two = "clear code helps teams"
words_one = set(text_one.lower().split())
words_two = set(text_two.lower().split())
shared = words_one & words_two
combined = words_one | words_two
if not combined:
    score = 100.0
else:
    score = 100 * len(shared) / len(combined)
print(f"Score: {score:.1f}%")
print("Common words:", sorted(shared))