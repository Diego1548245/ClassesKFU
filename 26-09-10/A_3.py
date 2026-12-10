word = input("Enter a word: ")

result = len(word) > 5 and word[0] < "m"

print("More than 5 letters and starts before m:", result)