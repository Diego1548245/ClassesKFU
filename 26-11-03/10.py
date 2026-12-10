s = input("Text: ").strip()
old = input("Old substring: ")
new = input("New substring: ")



print(s.find(old))
print(s.replace(old, new))