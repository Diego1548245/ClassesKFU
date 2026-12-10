s = input("Text: ")

s = s.strip()
s = s[0].upper() + s[1:]
if not s.endswith("."):
    s = s + "."

palabras = len(s.split())
minus = s.lower()
vocales = minus.count("a") + minus.count("e") + minus.count("i") + minus.count("o") + minus.count("u")
posicion = s.find("text")

print(s, "· Words:", palabras, "· Vowels:", vocales, "· 'text' at:", posicion)