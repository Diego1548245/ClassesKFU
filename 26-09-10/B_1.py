password = input("Enter password: ")

if len(password) >= 8 and password != "password":
    print("Correct")
else:
    print("Incorrect")