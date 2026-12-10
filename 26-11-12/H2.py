text = "red blue red green blue"
words = text.split()
distinct_words = set(words)
print("Total:", len(words))
print("Distinct:", len(distinct_words))
print("Alphabetical:", sorted(distinct_words))