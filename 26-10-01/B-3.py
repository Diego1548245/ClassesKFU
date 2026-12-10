n = 0
key = "helloworld"

while True:
    password = input("Password: ")
    if password == key:
        print("Welcome")
        break
    n += 1
    if n == 5:
        print("BLocked")
        break