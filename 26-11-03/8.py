s = input("Text: ")
substring = input("Searching for: ")

text = s.find(substring)

if text == -1:
    print(text)
else:
    print(text)
    print(s[:text])
    print(s[text + len(substring):])