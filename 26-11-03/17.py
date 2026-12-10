s = input("Text: ").split(";")

a = [tag.strip() for tag in s]

for i in a:
    if i == "":
        a.remove(i)

d = " / ".join(a[::-1])
print(d)