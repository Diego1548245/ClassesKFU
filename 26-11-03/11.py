s = input("Text: ")
fields = s.split(";")

for field in fields:
    key, value = field.split("=")
    key = key.strip()
    value = value.strip().replace("_", " ")
    print(key + ": " + value)