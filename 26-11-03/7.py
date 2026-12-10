source_text = input("Source text: ")
old = input("Substring old: ")
replacement = input("Replacement: ")

if old == "":
    print("Substring old cannot be empty")

else:
    new_text = source_text.replace(old, replacement)
    print(source_text, new_text)