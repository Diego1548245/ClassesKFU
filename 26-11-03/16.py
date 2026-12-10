s = input("Text: ")
o = input("Substring: ")

counter = 0
index = 0

while True:
    index = s.find(o, index)
    if index == -1:
        break
    counter += 1
    index += 1  

print(counter)