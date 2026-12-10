w = input("")
palindrome = bool
for i in range(len(w) // 2):
    if w[i] != w[- (i + 1)]:
        palindrome = False
    else:
        palindrome = True
print("Palindrome") if palindrome else print("Not palindrome")