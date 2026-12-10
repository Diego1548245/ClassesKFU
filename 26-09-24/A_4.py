word1 = input("First word: ")
word2 = input("Second word: ")

if len(word1) == len(word2) :
    print("Same lenght")

else : print("First word is longer") if len(word1) > len(word2) else print("Second word is longer")