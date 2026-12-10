text = input()

total = 0
let = 0
dig = 0
oth = 0
spaces = 0

current_word = ""
longest_word = ""

# One pass over the text to gather counts and find the longest word
for ch in text:
    total += 1
    
    # Categorize the character
    if ch.isalpha():
        let += 1
    elif ch.isdigit():
        dig += 1
    else:
        oth += 1

    # Track words using spaces as delimiters
    if ch == ' ':
        spaces += 1
        # Check if the completed word is the longest so far
        if len(current_word) > len(longest_word):
            longest_word = current_word
        current_word = ""  # Reset the word accumulator
    else:
        current_word += ch

# Check the last word after the loop ends
if len(current_word) > len(longest_word):
    longest_word = current_word

# Calculate total words (assuming no leading/trailing spaces)
if total > 0:
    words = spaces + 1
else:
    words = 0

# Print the report metrics
print(f"Characters: {total}")
print(f"Letters: {let}  Digits: {dig}  Other: {oth}")
print(f"Words: {words}")
print(f"Longest: {longest_word} ({len(longest_word)})")

# Print the vowel histogram using five small loops without using .count()
for v in "aeiou":
    vowel_count = 0
    for ch in text:
        if ch.lower() == v:
            vowel_count += 1
    print(v + ": " + "*" * vowel_count)